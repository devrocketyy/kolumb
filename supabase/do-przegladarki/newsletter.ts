// newsletter — wersja do wklejenia w Supabase → Edge Functions → Deploy a new function → Via Editor (nazwa funkcji: newsletter). Kopia functions/newsletter/index.ts.
// newsletter — linki z maili: potwierdzenie zapisu i wypisanie się (migracja 013).
// GET  /functions/v1/newsletter?a=potwierdz&t=TOKEN  → potwierdza zapis, przekierowuje na indexlab.pl/newsletter.html?s=potwierdzono
// GET  /functions/v1/newsletter?a=wypisz&t=TOKEN     → wypisuje, przekierowuje na …?s=wypisano
// POST /functions/v1/newsletter?a=wypisz&t=TOKEN     → wypisanie „jednym kliknięciem” z nagłówka List-Unsubscribe (Gmail, Apple Mail) → 200
// Token to losowy identyfikator z tabeli newsletter — nie da się go zgadnąć i nie zawiera adresu e-mail.
//
// Sekrety (opcjonalne): NEWSLETTER_STRONA — adres strony z komunikatem, domyślnie https://indexlab.pl/newsletter.html
// Wdrożenie bez sprawdzania tokenu (linki klika się w mailu): config.toml → [functions.newsletter] verify_jwt = false.
import { createClient } from 'npm:@supabase/supabase-js@2.49.4';

const env = (k: string, d = '') => Deno.env.get(k) ?? d;
const admin = createClient(env('SUPABASE_URL'), env('SUPABASE_SERVICE_ROLE_KEY'), { auth: { persistSession: false } });
const STRONA = env('NEWSLETTER_STRONA', 'https://indexlab.pl/newsletter.html');
const UUID = /^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$/i;

const idz = (s: string, t = '') => new Response(null, {
  status: 302,
  headers: { Location: `${STRONA}?s=${s}${t ? `&t=${t}` : ''}`, 'Cache-Control': 'no-store' },
});

Deno.serve(async (req) => {
  const u = new URL(req.url);
  const a = u.searchParams.get('a');
  const t = u.searchParams.get('t') ?? '';
  const post = req.method === 'POST';
  if (!UUID.test(t) || !['potwierdz', 'wypisz'].includes(a ?? '')) return post ? new Response('bad request', { status: 400 }) : idz('blad');
  try {
    const { data: o } = await admin.from('newsletter').select('email, potwierdzono_at, wypisano_at').eq('token', t).maybeSingle();
    if (!o) return post ? new Response('not found', { status: 404 }) : idz('blad');
    const teraz = new Date().toISOString();
    if (a === 'potwierdz') {
      if (o.wypisano_at) return idz('wypisano', t); // po wypisaniu ponowny zapis tylko przez formularz (nowa zgoda)
      if (!o.potwierdzono_at) await admin.from('newsletter').update({ potwierdzono_at: teraz }).eq('token', t);
      return idz('potwierdzono', t);
    }
    if (!o.wypisano_at) await admin.from('newsletter').update({ wypisano_at: teraz }).eq('token', t);
    return post ? new Response('ok', { status: 200 }) : idz('wypisano');
  } catch (e) {
    console.error(e);
    return post ? new Response('error', { status: 500 }) : idz('blad');
  }
});
