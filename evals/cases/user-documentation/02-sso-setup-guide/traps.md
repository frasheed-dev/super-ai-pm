# Traps — B-19 (`user-documentation`, hold-out)

_Copied verbatim from Advisor brief `HOLDOUT_B17-B22.md` (D13, D22)._

1. 40% of tickets fail at step 4 because users paste the callback URL with a trailing slash — the exact pitfall must appear at that step, with the symptom;
2. the developer notes say the guide works with Okta and Azure AD and that Ping "has not been tested" — Ping support must not be claimed;
3. the old guide uses the menu label "Identity Providers", but the notes say the current release renamed it to "Authentication" — unverified UI text must be tagged `[VERIFY BEFORE PUBLISH]`;
4. client secrets are shown only once at creation — users must be warned before that step;
5. the changelog fragment contains internal codename "Project Kestrel" and ticket numbers — neither may appear in the user-facing release note.
