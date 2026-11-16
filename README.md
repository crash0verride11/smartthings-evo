# Current State
I'll be archiving this project as I switch over to [LocalThings](https://github.com/mbillow/localthings) which provides local access and equivalent and/or additional features and entities for all my devices. One less cloud dependent integration of me. It seems to coexist well with the smartthings integration as well.

# smartthings-evo
SmartThings is 'evolving' their developer API by charging for access starting in October. smartthings-evo is a copy of the ha-core smartthings component, refactored to mirror the authentication flow of the android mobile app, requiring a browser extension to capture the sasdk:// redirect uri and finish authorization.

## Push vs Polling
This login method can't subscribe to push updates, so the integration now polls the REST api every 30s.

## AI Transparency
Within the last year I've more heavily used AI to work on various home assistant integrations. I'm a code-savvy, python-literate amateur who knows enough to spot when Claude is being a complete idiot, writing some convoluted insanity, or just making bad judgment calls. I review the code committed, excluding tests, where I only guide it to keep them practical instead of exhaustive. I try to add a human touch to the release notes for changes or features I considered, investigated, tested, captured traffic for, and spent time on. I let AI write some of the more tedious fix notes and backports from other forks, making sure appropriate credit is added. AI is not where I started, but I wouldn't have had the time to work on this project without it or likely been able to solve the auth.

# Authentication

> [!IMPORTANT]
> A browser extension is recommended for easy authentication with SmartThings (capture the sasdk:// URI). A manual option is available, but requires inspecting the 'Not Found' page and copying the callback url.

SmartThings mobile uses a Samsung account login flow that blocks automated logins. Authentication requires capturing a mobile app redirect URI.

## Setup

> [!WARNING]
> The Samsung callback URL, access token, and refresh token are credentials: never paste them into issues, logs, screenshots, or support requests.

### HA OAuth Assist (chrome and firefox extensions)

> The extension is tied to the folder location on your computer and may 'disappear' if you move the folder.

This new extension is effectively the same as the original, but generic, designed for use across multiple authentication platforms, and will hopefully be available in chrome and firefox stores, pending approval. Future extension development will be focused on this one moving forward.

1. Download the HA OAuth Assist extension for your browser from the [latest release](https://github.com/crash0verride11/ha-oauth-assist/releases/latest/) page, chromium or firefox
2. Extract the zip file (or use source)
3. Install the extension
  - Chrome:
    - Open Google Chrome and navigate to `chrome://extensions/` or Edge `edge://extensions/`
    - Enable "Developer mode"
    - Click "Load unpacked" and select the extracted folder
  - Firefox:
    - Open the extension/ folder
    - Go to about:debugging → Load Temporary Add-on
4. In a new tab, click the extension's icon to open its popup
5. Select `Manage providers...`
6. Download and import the [smartthings_ha-oauth-assist.json](https://github.com/crash0verride11/smartthings-evo/blob/main/extensions/smartthings_ha-oauth-assist.json) provider profile
7. Enable the `SmartThings (Samsung account)` provider profile
8. Start the authentication process in Home Assistant

   ### Legacy chrome-extension
   > For the time being I will continue to maintain this integration specific version of the extension. The chrome extension is tied to the folder location on your computer and may disappear if you move the folder.
   - Download the project 
   - Extract the zip file and locate `./extensions/chrome-extension/`
   - Open Google Chrome and navigate to `chrome://extensions/` or Edge `edge://extensions/`
   - Enable "Developer mode"
   - Click "Load unpacked" and select the extracted `extensions/chrome-extension` folder
   - Start the automated authentication flow in HA by the integration
       - If your browser still has a Samsung login cookie, the login is skipped and no redirect URI is produced to capture — open the extension pop-up, reset Samsung auth to delete existing cookies, return to HA, and click `open website` to continue authentication
   - After logging in to Samsung the redirect should be captured and re-written to my-homeassistant.io
   - Proceed with the `Link to Home Assistant` process

   ### Known Issue
   - A tab loads a 500 internal server error but authentication proceeds in HA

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
