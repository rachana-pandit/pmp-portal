# PMP Prep Portal — standalone (Firebase)  

A self-contained study portal with Google sign-in. All of a user's data (quiz
progress, in-place edits, highlights, exam date, uploads) is stored in their own
Firestore account. Installable on Android / iPhone as a PWA.

Firebase project: **pmp-portal-a488e**

## One-time setup (you've mostly done this)
1. Authentication → Sign-in method → **Google** = Enabled (support email set).
2. Firestore Database created (Production mode).

## Deploy (Firebase Hosting — recommended)
Needs Node.js installed. In this folder:
```bash
npm install -g firebase-tools     # once
firebase login                    # opens the browser, sign in with the same Google account
firebase deploy                   # pushes the site AND the Firestore security rules
```
When it finishes it prints a **Hosting URL** like:
  https://pmp-portal-a488e.web.app
That URL is your app. Google sign-in works there automatically (Firebase Hosting
domains are pre-authorised).

> If `firebase deploy` asks you to pick a project, choose **pmp-portal-a488e**
> (already set in .firebaserc).

## Security rules
`firestore.rules` restricts every user to their own data
(`data/users/<their-uid>/...`). `firebase deploy` uploads them. To set them by
hand instead: Firebase console → Firestore → **Rules** → paste the contents of
`firestore.rules` → **Publish**.

## Install as an app
- **Android (Chrome):** open the URL → menu ⋮ → **Install app / Add to Home screen**.
- **iPhone (Safari):** open the URL → Share → **Add to Home Screen**.
It opens full-screen with its own icon.

## Files
- `index.html` — the app (same features as the Claude version) plus a Firebase
  adapter and Google login gate.
- `library.json`, `img180/` — content.
- `manifest.webmanifest`, `sw.js`, `icon-*.png` — PWA (installable, offline shell).
- `firebase.json`, `.firebaserc`, `firestore.rules` — deploy + security config.

## Note
The Upload → *auto-analyse* feature uses Claude and only works in the Claude
version of the portal; here the Upload tab will say analysis isn't available.
Everything else works fully.
