# Contributing

Thank you for helping! New contributors are welcome, and so are developers listing their own apps.

## What we list

Open-source Mac apps and tools that are **ready for everyday use**. There is no limit per developer: every app is judged on its own.

### Readiness matrix

An app needs all six:

| | Requirement | How we check |
|---|---|---|
| 1 | **Open** | Public source code and an open-source license |
| 2 | **Installable** | A published release or package, with install steps in the README |
| 3 | **Stable** | The developer doesn't call the Mac version alpha, beta, preview or experimental |
| 4 | **Proven** | First public release at least 30 days ago |
| 5 | **Maintained** | Changed in the last 12 months, and not archived |
| 6 | **Honest** | Costs, sensitive permissions, data sent to servers and missing notarization are stated openly |

Tests, automatic builds and notarization by Apple are good signs, but not required.

**Not ready yet?** That is not a no. We say what is missing, and you are welcome back once it is done. Listed apps are held to the same rules: we contact the developer before removing an app that has an active developer.

## Add an app

1. Check that it isn't on the list or in an [open pull request](https://github.com/sraodev/awesome-macOS/pulls) already.
2. Add one line to the category that fits, in alphabetical order:

   ```markdown
   - [App Name](https://github.com/you/your-app) ![Stars](https://img.shields.io/github/stars/you/your-app?style=flat&label=%E2%98%85&color=555) - What it does, in one sentence.
   ```

   Replace `you/your-app` in both places. The second one shows your GitHub stars, and there is no minimum.

3. Open a pull request with one app in it, and fill in the short checklist.

If no category fits, pick the closest one and say so in the pull request.

## Write a good description

- Say what the app does. Leave out words like "best" and "amazing".
- Start with a capital letter and end with a period.
- Leave out "free", "open-source" and "for macOS", because everything here is.
- Mention limits people should know first, such as "Apple silicon only" or "macOS 26 or later".

## Tell people what to expect

Please say so in the pull request if the app:

- **isn't notarized by Apple:** add 🔓 at the end of the line
- **has paid features**
- **needs sensitive permissions,** such as camera, microphone, screen recording or accessibility
- **sends data to a server**

None of these keeps an app off the list. Hiding them does.

## Check your change

Three checks run on pull requests: format, dead links, and the parts of the readiness matrix that GitHub can answer. A maintainer reviews the rest. To run the format check yourself:

```sh
python3 scripts/check_list.py
```

## Fix or remove an entry

Dead links, abandoned apps and wrong descriptions are all worth a pull request or an [issue](https://github.com/sraodev/awesome-macOS/issues/new/choose). An app may be removed if it is abandoned, no longer open source, or unsafe. An unsafe app is removed right away.

Please also follow the [code of conduct](CODE_OF_CONDUCT.md).
