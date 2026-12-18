# CCNA practice quiz

[Play online on GitHub Pages](https://madi007234.github.io/CCNA-Cisco/). Each round draws 10 different questions at random. There is no topic picker. The quiz shows one question at a time, explains the answer, and reports a score at the end.

The browser quiz draws only from 478 verified questions in the instructor's own INF 313 question bank. It uses questions with one independently verified answer. The original Drive files and unverified questions are not part of the site. No account is required and no quiz result is uploaded. The separate command-line self-checks still use the repository's own practice exercises.

For offline use, download the repository and open `quiz/index.html` in a browser. GitHub's file viewer displays the HTML source rather than running it.

Rebuild and run the developer tests after editing `quiz/drive-bank.json`:

```sh
python3 quiz/build.py
node --test quiz/test.mjs
```

Use `py -3` on Windows. Node.js is only needed for developer tests, not to take the quiz.
