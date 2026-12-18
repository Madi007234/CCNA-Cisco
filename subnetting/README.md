# Subnetting practice

[Open the trainer on GitHub Pages](https://madi007234.github.io/CCNA-Cisco/subnetting/).

Work through 500 address-planning cases, with 250 for IPv4 and 250 for IPv6. The trainer shuffles one mixed deck, shows one task at a time, and checks each typed field. If an answer is wrong, it shows the expected value, explains the rule, and works through the steps.

No sign-in is needed. The browser stores the current deck, answers, and score locally on the device. The trainer does not send results to a server.

## Run it locally

From the repository root, run `python3 -m http.server 8000 --bind 127.0.0.1` (or `py -3 -m http.server 8000 --bind 127.0.0.1` on Windows). Open `http://127.0.0.1:8000/subnetting/`. The local HTTP server is needed to load the browser modules.

```sh
node --test subnetting/subnetting.test.mjs
```
