# Szablony e-maili IndexLab (Supabase Auth)

Gotowe szablony HTML w stylu aplikacji (oryginalne logo, ciemny nagłówek z kolorami przedmiotów, imię ucznia z konta).
Uwaga: edycja szablonów w Supabase działa dopiero po włączeniu własnego SMTP (Resend, `mail.indexlab.pl`).

| Plik | Szablon w Supabase | Temat (Subject) |
|---|---|---|
| `potwierdzenie-konta.html` | Confirm signup | `Potwierdź konto w IndexLab 🚀` |
| `link-logowania.html` | Magic Link | `Twój link do logowania do IndexLab 🔑` |
| `reset-hasla.html` | Reset Password | `Ustaw nowe hasło w IndexLab 🔒` |
| `zmiana-emaila.html` | Change Email Address | `Potwierdź nowy adres e-mail w IndexLab ✉️` |

## Jak wgrać (ok. 5 min)

1. Supabase → projekt IndexLab → **Authentication → Emails** (zakładka **Templates**).
2. Wybierz szablon (np. *Confirm signup*), wpisz **Subject** z tabeli.
3. W polu **Message body** usuń wszystko i wklej całą zawartość pliku `.html`.
4. **Save changes**. Powtórz dla pozostałych szablonów.
5. Test: załóż konto na nowy adres e-mail i sprawdź wiadomość (także w Gmailu na telefonie).

Zmienne Supabase użyte w szablonach: `{{ .ConfirmationURL }}`, `{{ .Data.imie }}` (imię podane przy rejestracji).

## Nadawca „IndexLab” zamiast „Supabase Auth” (zalecane)

Domyślnie maile idą z adresu Supabase i z limitem kilku wiadomości na godzinę — do startu sprzedaży trzeba
własnego SMTP: **Authentication → Emails → SMTP Settings → Enable custom SMTP**.

- Dostawca np. Resend lub Brevo (darmowy pakiet wystarcza na start; koszt i wybór — decyzja właściciela).
- Wymaga domeny (np. `indexlab.pl`) i dodania rekordów DNS (SPF, DKIM) u dostawcy domeny.
- Nadawca: `IndexLab <konto@indexlab.pl>`.
- Hasło/klucz SMTP wpisuje się tylko w panelu Supabase — nigdy w repozytorium ani w czacie.
