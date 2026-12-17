# Custom domain: community.datawithly.com

The web runs on Vercel; the API runs on the home server and is reached through Vercel (`/api/*` proxy).
Changing the address touches 4 places. Do them in this order.

## 1. Vercel: add the domain
1. vercel.com → project → **Settings → Domains** → **Add** → `community.datawithly.com`.
2. Vercel shows the DNS record to create (usually `CNAME community → <value shown by Vercel>`). Keep the page open.

## 2. DNS of datawithly.com: create the record
At the provider that manages the DNS of `datawithly.com`:

| Type | Name / Host | Value | TTL |
|---|---|---|---|
| CNAME | `community` | the value Vercel shows | Auto / 3600 |

- Cloudflare: set **Proxy status = DNS only** (grey cloud).
- Wait until Vercel shows **Valid Configuration** (minutes to a few hours). HTTPS is issued automatically.
- Check: `nslookup community.datawithly.com` returns Vercel's address.

## 3. Server: new public address
Run `scripts\set_site_url.cmd`. It sets `PUBLIC_BASE_URL=https://community.datawithly.com` in
`/opt/lydata/.env.production`, restarts the api, updates the local `.env`, then checks
`https://community.datawithly.com/api/auth/providers` (expects `{"google":true,"github":true}`).

## 4. Google and GitHub sign-in
Without this step the Google / GitHub buttons fail with `redirect_uri_mismatch`.

**Google**: console.cloud.google.com → APIs & Services → Credentials → the LYDATA OAuth client:
- Authorized JavaScript origins: add `https://community.datawithly.com`
- Authorized redirect URIs: add `https://community.datawithly.com/api/auth/oauth/google/callback`
- Keep the old vercel.app entries while both addresses are in use. Save (takes effect within minutes).

**GitHub**: github.com → Settings → Developer settings → OAuth Apps → the LYDATA app:
- Homepage URL: `https://community.datawithly.com`
- Authorization callback URL: `https://community.datawithly.com/api/auth/oauth/github/callback`
- GitHub allows one callback URL: after this, GitHub sign-in only works on the new address.

## 5. Test
- Sign in with Google, with GitHub, with email + password.
- "Forgot password": the email link must start with `https://community.datawithly.com`.
- Open a certificate: the verification link uses the new address.

## Notes
- `community-lydata.vercel.app` keeps working; sessions are per domain, so learners sign in once on the new address.
- Optional: on Vercel → Domains, set `community.datawithly.com` as the primary domain.
- Update links that point to the old address: datawithly.com menu, Facebook / TikTok bios, Zalo, slides.
