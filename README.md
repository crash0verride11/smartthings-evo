# Current State
I'll be archiving this project as I switch over to [LocalThings](https://github.com/mbillow/localthings) which provides local access and equivalent and/or additional features and entities for all my devices. One less cloud dependent integration of me. It also coexists well with the smartthings integration.

# smartthings-evo
SmartThings is 'evolving' their developer API by charging for access starting in October. smartthings-evo is a copy of the ha-core smartthings component, refactored to mirror the authentication flow of the android mobile app, requiring a browser extension to capture the sasdk:// redirect uri and finish authorization.

## Push vs Polling
This login method can't subscribe to push updates, so the integration now polls the REST api every 30s.

## AI Transparency
Within the last year I've more heavily used AI to work on various home assistant integrations. I'm a code-savvy, python-literate amateur who knows enough to spot when Claude is being a complete idiot, writing some convoluted insanity, or just making bad judgment calls. I review the code committed, excluding tests, where I only guide it to keep them practical instead of exhaustive. I try to add a human touch to the release notes for changes or features I considered, investigated, tested, captured traffic for, and spent time on. I let AI write some of the more tedious fix notes and backports from other forks, making sure appropriate credit is added. AI is not where I started, but I wouldn't have had the time to work on this project without it or likely been able to solve the auth.

# Authentication

> [!IMPORTANT]
> A browser extension is recommended for easy authentication with SmartThings (capture the sasdk:// URI). A manual option is available, instructions below the extension.

This integration uses the SmartThings mobile API endpoints and requires capturing a mobile app redirect URI that  browsers won't load.

## Setup

> [!WARNING]
> The Samsung callback URL, access token, and refresh token are credentials: never paste them into issues, logs, screenshots, or support requests.

### SmartThings OAuth Helper (chrome-extension)

> The extension is tied to the folder location on your computer and may 'disappear' if you move the folder.

1. Download the project
2. Extract the zip file and locate `./extensions/chrome-extension/`
3. Open Google Chrome and navigate to `chrome://extensions/` or Edge `edge://extensions/`
4. Enable "Developer mode"
5. Click "Load unpacked" and select the extracted `extensions/chrome-extension` folder
6. In Home Assistant, add the integration and choose `Automatic (SmartThings OAuth Helper extension)`
   - If your browser still has a Samsung login cookie, the login is skipped and no redirect URI is produced to capture — open the extension pop-up, reset Samsung auth to delete existing cookies, return to HA, and click `open website` to continue authentication
7. After logging in to Samsung the redirect is captured and re-written to my.home-assistant.io
8. Proceed with the `Link to Home Assistant` process

### Known Issue
- A tab loads a 500 internal server error but authentication proceeds in HA

## Manual Authentication
> No extension is required, but the process is not intuitive. These steps are written for Chrome and Edge; other browsers may label the developer tools differently. Look for the `<body onload=…>` line containing `sasdk://`.

1. Start the integration (or reauthentication) and choose **Manual (copy the callback from the page source)**.
2. Open the sign-in link from the form in a **private (incognito) window**, or clear any samsung.com cookies from your browser first. If you are already signed in to Samsung, a page with **Continue** and **Cancel** buttons loads instead of the sign-in form, and there is no way to get the callback URI.
3. Sign in to your Samsung account. A page with a spinning wheel loads and **keeps spinning**. That is expected.
   - If Samsung shows another prompt along the way other than 2FA, (for example, asking you to change your password), the final page may not include the callback. Close the private window and open the sign-in link from the form in a new private window.
4. Open the browser's developer tools (`F12`, or `⌥⌘I` on a Mac) in that same tab and open the **Elements** tab. Unlike other mobile app sign-ins, the callback is **not** logged in the Console.
5. Near the top, find the `<body>` tag, which contains something similar to:
   ```
   <body onload="window.location.href='sasdk://saccount.auth.com.samsung.android.oneconnect?code=…&amp;api_server_url=…&amp;state=…&amp;status=new';">
   ```
6. Copy the `sasdk://` address and paste it into **Callback URL** field in Home Assistant.

The code expires about 5 minutes after sign-in, so paste it promptly. Keep the setup form open until you submit the URL. Treat that URL as a sign-in credential and keep it out of issue reports and screenshots.

### If the sign-in fails

Each sign-in leaves you signed in to Samsung, so any retry needs a fresh private window or cleared samsung.com cookies.

| What you see | Cause | What to do |
| --- | --- | --- |
| A page with **Continue** and **Cancel** buttons instead of the sign-in form | You are already signed in to Samsung in this browser | Close the private window (or clear your samsung.com cookies), then open the sign-in link from the current form again |
| Samsung asks you to change your password (or shows another prompt), and the final page has no `sasdk://` line | Samsung's extra prompt replaces the normal hand-off to the app | Close the private window and open the sign-in link from the current form in a new private window |
| The spinning-wheel page has no `<body onload="…sasdk://…">` line | Developer tools are open on a different tab, or the sign-in did not finish | Open developer tools in the sign-in tab; if the line still is not there, start over in a new private window |
| "The address belongs to another sign-in attempt" | The address came from an older sign-in, or the form was refreshed after an error and now shows a new sign-in link | Close the private window (or clear your samsung.com cookies), open the sign-in link from the current form, and paste the new address |
| "Samsung returned an error instead of a sign-in code" | The sign-in was cancelled or Samsung reported an error | Close the private window (or clear your samsung.com cookies) and sign in again from the current form |
| "The pasted callback URL was not valid" | Only part of the address was copied, or it has no `code` or `state` | Copy the entire `sasdk://` address, including everything after the `?` |
| "Could not exchange the callback for a token" | The code was already used or expired (about 5 minutes) before it was submitted | Sign in again from the current form in a new private window and paste the new address promptly |

## Verification checklist

- Run the automatic flow once with the extension reloaded after installation.
- If the browser has an existing Samsung session, use the extension's **Reset
  Samsung Auth** action or sign out first so the flow starts with `status=new`.
- Confirm the SmartThings entry is created and devices appear.
- Allow one 30-second polling interval and confirm device state updates.
- If automatic sign-in fails, use the manual copy/paste path before collecting
  diagnostics; redact the full callback URL first.

# Original codeowner
Thanks to joostlek for handling the integration thus far
