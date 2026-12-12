// Wspólne elementy funkcji płatności IndexLab (Supabase Edge Functions, Deno).
import Stripe from 'npm:stripe@17.7.0';
import { createClient } from 'npm:@supabase/supabase-js@2.49.4';

export const stripe = new Stripe(Deno.env.get('STRIPE_SECRET_KEY') ?? '', {
  httpClient: Stripe.createFetchHttpClient(),
});

// Klient z kluczem serwisowym — omija RLS, tylko po stronie serwera.
export const admin = createClient(Deno.env.get('SUPABASE_URL')!, Deno.env.get('SUPABASE_SERVICE_ROLE_KEY')!, {
  auth: { persistSession: false },
});

const ORIGIN = Deno.env.get('APP_URL') ?? '*';
export const cors = {
  'Access-Control-Allow-Origin': ORIGIN === '*' ? '*' : new URL(ORIGIN).origin,
  'Access-Control-Allow-Headers': 'authorization, x-client-info, apikey, content-type',
  'Access-Control-Allow-Methods': 'POST, OPTIONS',
};

// Dwie aplikacje (app.indexlab.pl i kursy.indexlab.pl) wołają te same funkcje — sekret APP_URLS (adresy po przecinku).
// Bez APP_URLS działa jak dotąd: tylko APP_URL.
const ORIGINS = (Deno.env.get('APP_URLS') || Deno.env.get('APP_URL') || '*').split(',').map((u) => u.trim()).filter(Boolean);
export function corsDla(req: Request) {
  if (ORIGINS.includes('*')) return cors;
  const dozwolone = ORIGINS.map((u) => new URL(u).origin);
  const o = req.headers.get('Origin') ?? '';
  return { ...cors, 'Access-Control-Allow-Origin': dozwolone.includes(o) ? o : dozwolone[0], Vary: 'Origin' };
}
export const jsonDla = (req: Request, body: unknown, status = 200) =>
  new Response(JSON.stringify(body), { status, headers: { ...corsDla(req), 'Content-Type': 'application/json' } });

// Aplikacja kursowa (kursy.indexlab.pl) i jej kursy. Lista musi zgadzać się z migracją 014 (check w dostep_kurs).
export const kursUrl = (hash: string) => `${(Deno.env.get('APP_URL_KURSY') ?? 'https://kursy.indexlab.pl').replace(/\/+$/, '')}/${hash}`;
export const KURSY = ['owopc', 'afryka'];

export const json = (body: unknown, status = 200) =>
  new Response(JSON.stringify(body), { status, headers: { ...cors, 'Content-Type': 'application/json' } });

// Zalogowany uczeń na podstawie tokenu z nagłówka Authorization.
export async function uczen(req: Request) {
  const token = (req.headers.get('Authorization') ?? '').replace(/^Bearer\s+/i, '');
  if (!token) return null;
  const { data, error } = await admin.auth.getUser(token);
  return error ? null : data.user;
}

// Klient Stripe przypisany do ucznia (tworzony przy pierwszym zakupie).
export async function klientStripe(uid: string, email?: string) {
  const { data } = await admin.from('dostep').select('stripe_customer').eq('user_id', uid).maybeSingle();
  if (data?.stripe_customer) {
    // klient mógł powstać na innym koncie/trybie Stripe (np. test → produkcja) — wtedy tworzymy nowego
    try {
      const c = await stripe.customers.retrieve(data.stripe_customer as string);
      if (!(c as { deleted?: boolean }).deleted) return data.stripe_customer as string;
    } catch { /* brak takiego klienta na tym koncie */ }
  }
  const c = await stripe.customers.create({ email, metadata: { user_id: uid } });
  await admin.from('dostep').upsert({ user_id: uid, stripe_customer: c.id, updated_at: new Date().toISOString() });
  return c.id;
}

export const appUrl = (hash: string) => `${(Deno.env.get('APP_URL') ?? '').replace(/\/+$/, '')}/${hash}`;

// Przedmioty, które można kupić osobno. Lista musi zgadzać się z migracją 004 (check w dostep_przedmiot).
export const PRZEDMIOTY = ['biologia', 'chemia', 'geografia', 'historia', 'wos'];
export const listaPrzedmiotow = (x: unknown): string[] => {
  const arr = Array.isArray(x) ? x : String(x ?? '').split(',');
  return [...new Set(arr.map((v) => String(v).trim()).filter((v) => PRZEDMIOTY.includes(v)))].sort();
};
