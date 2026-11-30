# DIGIVATIONS XGENS COMMUNITIES — website

Public website for DIGIVATIONS and its affiliates. Plain HTML and CSS: no build step and no server.

## Publish with GitHub Pages
1. On GitHub, open this repository, then **Settings → Pages**.
2. Under **Build and deployment**, choose **Deploy from a branch**, then branch **main** and folder **/ (root)**. Save.
3. After a minute or two the site appears at `https://<your-account>.github.io/digivations-website/`.

## Domain: DIGIVATIONSACADEMIES.org
The `CNAME` file in this repository already names `digivationsacademies.org`. XGENS.org, DIGIVATIONSXGENS.org and DIGIVATIONSCOMMUNITIES.org are not touched.
1. **First**, in **Settings → Pages → Custom domain**, enter `digivationsacademies.org` and save. (Doing this before changing DNS prevents someone else from claiming the domain on GitHub.)
2. **Then**, at your domain registrar, add these records for `digivationsacademies.org`:
   - Four **A** records, host `@`: `185.199.108.153`, `185.199.109.153`, `185.199.110.153`, `185.199.111.153`
   - One **CNAME** record, host `www`, pointing to `<your-github-account>.github.io`
   - Remove any other A, ALIAS or forwarding records on `@` and `www` for this domain.
3. For **digivationsacademies.com** and **digivationsacademies.net**, use the registrar's domain forwarding (a permanent 301 redirect) to `https://digivationsacademies.org`. GitHub serves only one domain per site, so the other two forward to it.
4. Wait for DNS to update (up to 24 hours), then tick **Enforce HTTPS** in Settings → Pages.

## Website forms (enquiries)
The School enquiry, Communities and Playing Field of Life forms all use `forms.js`.
- **Now:** each form opens the visitor's email program with a message to Dr.Steve@DIGIVATIONSXGENS.org.
- **Automatic delivery (recommended):** go to https://web3forms.com, enter Dr.Steve@DIGIVATIONSXGENS.org and copy the access key they email you. In this repository open `forms.js`, tap the pencil, paste the key between the quotes on the line `var DIGI_FORM_KEY = "";`, then Commit changes. Enquiries then arrive by email even when the visitor has no email program set up. The free plan covers 250 a month.
- Every enquiry email contains a block starting `=== DIGIVATIONS ENQUIRY ===`. Paste the email into either console (**+ Add contact or email → Import website enquiries**) to add the person as a contact.
- Every form asks people to confirm they are 18 or older; parents and guardians write on behalf of young people.

## Outreach console (staff)
`console.html` is the staff outreach console (linked from `staff.html`). All contacts and drafts are encrypted with the console password before they are saved, on the device or in `data/consoles.enc.json` in this repository. The encrypted file is public but unreadable without the password. Each device needs the password, and a GitHub key (Settings in the console) to sync. If the password is lost, the data cannot be recovered, so keep it safe and download CSV backups now and then.

## Still to fill in
- `about.html`: Roald Hoffmann's title and short biography (hidden until ready)
- `communities.html`: donation link (hidden until ready)
- The reel link, the confirmed camp names and the 2027 dates

## Editing
Each page is a single `.html` file. `build.py` is the script that generated these pages. Small text edits can be made directly in GitHub's editor (open the file, then the pencil icon).
