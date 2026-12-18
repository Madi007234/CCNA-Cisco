# Subnetting practice

[Open the trainer on GitHub Pages](https://madi007234.github.io/CCNA-Cisco/subnetting/).

Work through 500 address-planning cases, with 250 for IPv4 and 250 for IPv6. The trainer shuffles the selected deck, shows one task at a time, and checks each typed field. Switch address families to practice a specific one, or leave **Mixed** on. Hints and worked explanations are built in.

No sign-in is needed. The browser stores the current deck, answers, and score locally on the device. Changing the family starts a new deck. The trainer does not send results to a server.

## Run it locally

From the repository root, run `python3 -m http.server 8000 --bind 127.0.0.1` (or `py -3 -m http.server 8000 --bind 127.0.0.1` on Windows). Open `http://127.0.0.1:8000/subnetting/`. The local HTTP server is needed to load the browser modules.

```sh
node --test subnetting/subnetting.test.mjs
```
