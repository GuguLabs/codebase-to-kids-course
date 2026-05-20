# Safety Checklist

Use this before building the course.

## Must remove or hide from kid-facing material

- Secret keys, tokens, passwords, private URLs.
- Real payment, banking, or crypto transaction logic.
- Production database credentials.
- Personal data from real users.
- Private emails, phone numbers, addresses, precise locations.
- Adult, violent, hateful, or explicit content.
- Commands that delete files, wipe data, change permissions broadly, or install unknown code.

## Must convert to safe simulation

If the original project uses risky external services, create a toy version:

- Replace real payment with “pretend coins.”
- Replace real login with “choose a nickname.”
- Replace production database with local sample JSON.
- Replace real API keys with fixed sample data.
- Replace network calls with provided examples.

## Terminal safety

For kids, prefer browser-only courses. If terminal use is needed:

- Put terminal steps in the adult/teacher guide.
- Explain what each command does.
- Avoid `sudo`, `rm -rf`, permission changes, curl-piped-to-shell, or global installs.

## Privacy

Never ask children to enter real names, birthdays, school names, addresses, phone numbers, or account credentials.

## Adult note template

> Adult note: This project originally includes [unsafe/advanced area]. The kid course uses a safe simulation instead. Do not connect this lesson to real accounts or production services.
