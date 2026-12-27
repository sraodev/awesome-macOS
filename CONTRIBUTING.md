# Contributing

Thank you for helping! New contributors are welcome, and so are developers listing their own apps.

## What we list

An app or tool that:

- runs on macOS and can be used today
- has public source code and an open-source license
- has a README that says what it does and how to install it
- does what its description says, with no hidden data collection

Each developer can have up to **3 apps** on the list, so there is room for everyone. Apps listed before this rule stay.

## Add an app

1. Check that it isn't on the list or in an [open pull request](https://github.com/sraodev/awesome-macOS/pulls) already.
2. Add one line to the category that fits, in alphabetical order:

   ```markdown
   - [App Name](https://github.com/you/your-app) - What it does, in one sentence.
   ```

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

Two checks run on pull requests: one for the format, one for dead links. To run the format check yourself:

```sh
python3 scripts/check_list.py
```

## Fix or remove an entry

Dead links, abandoned apps and wrong descriptions are all worth a pull request or an [issue](https://github.com/sraodev/awesome-macOS/issues/new/choose). An app may be removed if it is abandoned, no longer open source, or unsafe.

Please also follow the [code of conduct](CODE_OF_CONDUCT.md).
