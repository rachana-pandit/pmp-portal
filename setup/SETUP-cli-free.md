# CLI-free setup (no terminal, no laptop needed)

Everything below is done in a web browser. Once it's set up you never touch a
terminal again: you edit on GitHub, and your changes auto-deploy to
https://pmp-portal-a488e.web.app.

There are two independent parts. You can do Part A alone, Part B alone, or both.

- **Part A — Auto-deploy.** Push to GitHub → the site rebuilds itself. No `firebase deploy`.
- **Part B — In-app file analysis.** Turn the Upload tab's auto-analyse back on, using your own Claude key kept safely server-side.

---

## First: put the files at the repo ROOT

Your current repo has everything inside a `pmp-firebase-app/` folder. The
auto-deploy needs `firebase.json` and `index.html` at the **top level** of the repo.

Easiest path: create a fresh repo and upload the contents of this zip into it.

1. Go to https://github.com/new → name it e.g. `pmp-portal` → Create.
2. On the new repo page click **uploading an existing file**.
3. Drag in **everything inside this zip** (index.html, firebase.json, library.json,
   manifest.webmanifest, sw.js, the icon PNGs, the `mq9/` folder, the `.github/`
   folder, firestore.rules, .firebaserc). Commit.
   - GitHub's drag-and-drop keeps folders, so `.github/workflows/firebase-deploy.yml`
     and `mq9/` land in the right place.
   - If the `.github` folder doesn't appear after dragging (some browsers hide
     dot-folders), use **Add file → Create new file**, type
     `.github/workflows/firebase-deploy.yml` as the name, and paste the contents
     of that file from the zip.

---

## Part A — Auto-deploy on every push

You need a Firebase "service account" key (a JSON file that lets GitHub deploy for
you) and you store it as a GitHub secret.

### A1. Download the service account key (browser)
1. Open https://console.cloud.google.com/iam-admin/serviceaccounts?project=pmp-portal-a488e
   (sign in with the Google account that owns the Firebase project).
2. In the list find the account named **firebase-adminsdk-...@pmp-portal-a488e.iam.gserviceaccount.com**
   (Firebase created it for you). Click it.
   - If it isn't there, click **+ Create service account**, name it `github-deploy`,
     Create, then on the "grant access" step give it the role **Firebase Hosting Admin**
     (and **Cloud Run Viewer**), Done.
3. Open the **Keys** tab → **Add key** → **Create new key** → **JSON** → **Create**.
   A `.json` file downloads to your computer. Keep it private.

> If step 3 fails with "Unknown service account" or a 404, two Google APIs aren't
> on yet. Open each link, click **Enable**, wait a minute, then retry step 3:
> - IAM API: https://console.cloud.google.com/apis/library/iam.googleapis.com?project=pmp-portal-a488e
> - IAM Service Account Credentials API: https://console.cloud.google.com/apis/library/iamcredentials.googleapis.com?project=pmp-portal-a488e

### A2. Add it to GitHub as a secret
1. Your repo → **Settings** → **Secrets and variables** → **Actions**.
2. **New repository secret**.
   - Name: `FIREBASE_SERVICE_ACCOUNT`
   - Value: open the downloaded `.json` in a text editor, copy **all** of it, paste here.
3. **Add secret**. You can delete the downloaded file afterwards.

### A3. Done
The workflow file `.github/workflows/firebase-deploy.yml` is already in the zip. From
now on, any commit to the **main** branch runs it and deploys to your live site.
Watch it under the repo's **Actions** tab. First run takes a couple of minutes.

To edit content later: open `library.json` or `index.html` on GitHub, click the
pencil, edit, Commit → it redeploys itself.

---

## Part B — In-app file analysis with your own Claude key

Your key must never go in the website (anyone could read it and run up your bill).
Instead it lives in a tiny Cloudflare Worker — a free server endpoint — and the app
calls that. The key stays server-side as a secret.

### B1. Create the Worker
1. Sign up / log in at https://dash.cloudflare.com (free plan is fine).
2. Left sidebar → **Workers & Pages** → **Create** → **Create Worker**.
3. Give it a name (e.g. `pmp-analyse`) → **Deploy** (it deploys a hello-world first).
4. Click **Edit code**. Delete what's there, paste the **entire contents of
   `worker.js`** from this zip, then **Deploy**.

### B2. Add your Claude key as a secret
1. Still in the Worker → **Settings** → **Variables and Secrets** (or "Settings → Variables").
2. Under **Secrets**, **Add**:
   - Name: `ANTHROPIC_API_KEY`
   - Value: your Claude API key (starts with `sk-ant-...`), from
     https://console.anthropic.com/settings/keys
3. Save / Deploy.

### B3. Point the app at the Worker
1. Copy your Worker URL — shown at the top of the Worker page, like
   `https://pmp-analyse.YOUR-NAME.workers.dev`.
2. In your GitHub repo, open `index.html`, click the pencil, and find this line
   near the Firebase section (use the browser's find, Ctrl/Cmd-F, for `WORKER_URL`):
   ```js
   const WORKER_URL = "";
   ```
   Put your URL inside the quotes:
   ```js
   const WORKER_URL = "https://pmp-analyse.YOUR-NAME.workers.dev";
   ```
3. Commit. Part A redeploys the site automatically. The Upload tab's auto-analyse
   now works on your phone and laptop.

### Notes
- `worker.js` already restricts calls to your site
  (`https://pmp-portal-a488e.web.app`) so other sites can't use your key.
- The model is set near the top of `worker.js` (`MODEL = "claude-sonnet-5-5"`).
  If your account doesn't have that model, change it there and re-Deploy.
- Leave `WORKER_URL = ""` and the Upload tab simply stays off — everything else
  (quizzes, study pages, editing, Google sign-in, sync) works regardless.
