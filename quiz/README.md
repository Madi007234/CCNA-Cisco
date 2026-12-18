# CCNA practice quizzes

[Play online on GitHub Pages](https://madi007234.github.io/CCNA-Cisco/).

Download or clone the repository and open [index.html](index.html) in your browser. GitHub's file viewer shows the HTML as source. If you use **Download raw file**, save the result as `index.html` and open the downloaded file.

Start with Mixed Practice or select a topic. Answer one question at a time, review the explanation, and continue to the final score. Questions and choices are shuffled on each attempt. You can retry without an account. Scores stay on the current page and are never uploaded. The quiz runs entirely offline after download.

| Topic groups | What to use |
| --- | --- |
| ITN | Six checkpoints, plus a mixed practice final |
| ENSA | Five checkpoints and a mixed review |
| Supplemental | Switching, routing, IPv6, WAN, and automation |
| INF 313 | Original practice variants covering the same concepts as examples in the course question bank |

The questions are for practice. They are not official Cisco exam questions or a copy of a private course question bank. The answer keys are part of the public self-study tool, so do not use this page to administer a secure exam.

To update the quiz after editing a JSON question bank:

```sh
python3 quiz/build.py
node --test quiz/test.mjs
```

Use `py -3` on Windows. Node.js is only needed for the developer tests, not to take a quiz.
