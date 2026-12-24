# HAND Lab website | Maintenance handbook

Welcome to the website repository of the **Human Attention Network & Dynamics (HAND) Lab**, Department of Psychological Sciences, College of Education, Tarleton State University.

Our lab studies individual differences in human cognition, including attention and working memory, how to measure these differences, and how they shape thinking and behavior. The website introduces our research, people, selected works, news, and opportunities to join the lab.

This handbook is for the lab director, website administrators, and student workers. Most updates require only a web browser; no coding, RStudio, or Git installation is needed.

> [!IMPORTANT]
> **Always edit on the `editorial` branch.**
>
> Open the [HAND Lab Website Editor](https://app.pagescms.org/github/psychand/psychand.github.io/editorial) and bookmark this link for future use.
>
> Before making changes, confirm that the branch selector displays `editorial`. If it displays `main`, switch to `editorial` first.

## Quick links

- **[Live HAND Lab website](https://psychand.github.io/)**: what visitors see.
- **[Pages CMS editor](https://app.pagescms.org/github/psychand/psychand.github.io/editorial)** opens the `editorial` branch for website updates.
- **[GitHub repository](https://github.com/psychand/psychand.github.io)**: all website files and their change history.
- [Editorial branch](https://github.com/psychand/psychand.github.io/tree/editorial) | [Main branch](https://github.com/psychand/psychand.github.io/tree/main)
- **[Compare editorial with main](https://github.com/psychand/psychand.github.io/compare/main...editorial)** | [Pull requests](https://github.com/psychand/psychand.github.io/pulls): review and approve changes.
- **[Build and publish workflow](https://github.com/psychand/psychand.github.io/actions/workflows/pages.yml)**: test or publish the website.

## Contents

1. [How the website works](#1-how-the-website-works)
2. [Getting access](#2-getting-access)
3. [Editing content: student and admin guide](#3-editing-content-student-and-admin-guide)
4. [Reviewing and publishing: admin guide](#4-reviewing-and-publishing-admin-guide)
5. [Troubleshooting and undoing changes](#5-troubleshooting-and-undoing-changes)
6. [Website administration and semester maintenance](#6-website-administration-and-semester-maintenance)
7. [Technical reference](#7-technical-reference)
8. [Licensing](#licensing)

## 1. How the website works

The website is a static site: visitors see a web page built from the content and design files in GitHub. Pages CMS (Content Management System) provides an easy-to-use editing screen for those files. GitHub Pages hosts the website, and GitHub Actions runs checks and updates the public site.

We use two permanent branches in the repository for file management (working copies of the same repository):

- **`editorial`** is where we prepare and save changes for review before updating.
- **`main`** contains the approved version ready for publishing the live website.

Our normal workflow is:

**Edit in Pages CMS on `editorial` → Save → Admin reviews and merges the edits into `main` → Admin runs the publishing workflow → Check the live site**

Saving is not the same as publishing. Merging is not the same as publishing either. The public site updates only when an administrator runs our publishing workflow on `main` and it succeeds.

> [!IMPORTANT]
> Both branches of this repository are public. Being on `editorial` keeps changes off the live website, but not confidential. Do NOT upload private information, participant data, internal documents, credentials, unpublished research materials without approval, or photos without permission.

### Who does what?

- **Student editors** prepare assigned posts and approved images in Pages CMS, save on `editorial`, and tell Dr. Han Hao what is ready for review.
- **Admin** reviews the full set of changes, checks the preview and build, merges approved changes into `main`, and publishes the website.
- **Repository owner (also tech maintainer):** handles site settings, template or schema changes, permissions, and recovery.

Actual technical permissions depend on GitHub and Pages CMS settings. See [access management](#6-website-administration-and-semester-maintenance) for more details.

## 2. Getting access

### For student editors

1. Ask the lab admin to invite you to Pages CMS using your email address.
2. Open the invitation email and sign in using the email address that received it. An invited CMS collaborator does not need their own GitHub account.
3. Open the [HAND Lab Website Editor](https://app.pagescms.org/github/psychand/psychand.github.io/editorial).
4. Check the project menu at the top of the sidebar each time you open the editor. If it shows `main`, open the menu, select **Branch: main**, then choose **`editorial`** under it. If `editorial` is missing, contact the lab administrator before editing anything.
5. You should see the content sections listed in the sidebar. Contact the admin if the project or an assigned section is missing.

**Before each session**, agree on who will work on which post. Work only on the assigned entries such as in **Lab news**, **Research projects**, or **Works** and their approved images. Other sections may be visible but should remain unchanged most of the time. Double-check with admin if you would like to changing anything else, renaming files, or deleting posts or images.

### For administrators

Sign in to Pages CMS with your own GitHub account and the appropriate repository access. For reviewing and publishing, also sign in to [GitHub](https://github.com/). You may be able to read the public repository while signed out, but need access permission to make changes.

## 3. Editing content: student and admin guide

Open the [HAND Lab Website Editor](https://app.pagescms.org/github/psychand/psychand.github.io/editorial) and confirm that `editorial` is selected before starting any updates. The Pages CMS menu currently includes these sections.

- **Lab introduction and contact**: homepage, section introductions, affiliation, contact, and current opportunity.
- **People**: member profiles and headshots/avatars.
- **Research projects**: descriptions of the current primary projects in the lab.
- **Works**: publications, preprints, presentations, posters, ...etc.
- **Lab news**: short announcements of the happenings in the lab.
- **Prospective student FAQ**: questions and answers for students interested in joining.
- **Media**: approved photos and other image files for the website.

### Basic editing steps (same for all sections)

1. Select the relevant section in the CMS menu.
2. To edit an existing item, open its title. For a new person, project, work, or news item, choose **New entry**.
3. Complete the fields marked as required. Use clear, accurate, public-facing language. For a URL, enter the entire address, starting with `https://` (not just a domain or a local file path). Optional links can be left blank; if a link is provided, use a meaningful text label.
4. Review the contents and select **Save** (or **Create entry** for a new item). Wait for confirmation. Unsaved drafts are local to your browser; saving records the change on GitHub.
5. Send Dr. Hao one short message with the section, post title, changes and review status. Flag any unfinished items because everyone shares `editorial`. Your part is done after you send the message.

> **Example** — I updated “HAND at Psychonomics 2026” in Lab news on `editorial` and added an approved photo. Ready for review. The Works entry is still in progress.

If two editors changed the same item, the CMS may ask you to reconcile their changes. Check with the other editor before choosing between unfamiliar versions.

### Add or update a lab member

1. Open **People**. Select the existing member to update or create a new entry.
2. Fill in **Display name**, **Position or role**, **Team group**, and **Short biography**.
3. Choose the appropriate group: Director, Graduate Students, Undergraduate Researchers, Collaborators, or Alumni. The website sorts names alphabetically within each group.
4. For a photo, use the **Approved headshot** field to select or upload an image. Add a brief, factual **Headshot description** for accessibility, such as “Portrait of [name].” Leaving the photo blank shows initials instead.
5. Optionally, provide a public **Profile URL (HTTPS)** and a **Link text**, such as “Personal website.” Save.

After a member leaves, change their **Team group** to **Alumni** if they agree to remain listed. Update their role and bio as appropriate. Consult the administrator before deleting a profile or photo entirely.

### Upload or change a headshot

1. Use an approved, preferably square, reasonably sized image. The website accepts PNG, JPG/JPEG, WebP, GIF, and AVIF.
2. In a person's form, select the image field and choose an existing image or upload a new one. You can also use the CMS **Media** section first.
3. Organize images in the media library using folders if helpful (e.g., Profiles and News or Projects). Select images through the CMS rather than typing a local path from your computer. Use descriptive filenames, e.g., `first-last.jpg`.
4. Select the correct image in the person's form, add a description, and save. Check the association again before asking for review.

Do not rename or delete media that is still used. If replacing a picture, save the new file under a distinct name, update the profile, and verify the result before removing an unused old file.

### Add or update a research project

1. Open **Research projects** and select a project or create an entry.
2. Enter its **Project title**, **Research area**, and **Full project description (detail page)**. Add a **Brief homepage summary** (about 200 characters) to preview the question and approach in accessible language; if blank, the website uses a short excerpt of the full description.
3. The optional **Display order** controls the card position: smaller numbers come first; items with no number use the default value of 99. Ties are ordered by title.
4. Add an optional **Related URL (HTTPS)** and **Link text**, for example “Project materials.” For more resources, use **Additional supporting links**: add a row, enter the link text and complete HTTPS URL, and repeat as needed. All related and supporting links appear only when visitors open the project details. The homepage shows the project title, brief summary, View details, and optional featured photo.
5. Turn on **Feature on homepage** for up to three projects across the collection. Featured projects follow the Display order. If none are selected, the first three are shown automatically; if more than three are selected, only the first three selected entries are shown. All projects remain available under **View all research projects**.
6. Add photos if desired (see below), then save.

### Add a work (paper, poster, presentation, etc.)

1. Open **Works** and create a new entry or select an existing one.
2. Enter the **Work title**, **Authors (short display format)**, **Year**, **Journal or venue**, and **Full work description (detail page)**. For a conference poster, use the conference name as the venue.
3. Enter a working **Work link (HTTPS)**. This is required; use a DOI, publisher page, or an approved publicly accessible poster or preprint.
4. If available, enter an optional **Supporting material link** and **Supporting material link text**, such as “Open data” or “Analysis code.” If it is not appropriate to share the materials publicly, leave these blank.
5. Add any further resources using **Additional supporting links**. Each row has its own link text and full HTTPS URL. Supporting links, author/year/venue information, descriptions, and pictures appear on the detail page. The homepage shows the title, a brief summary, Open work, and View details. Add a **Brief homepage summary** of about 200 characters; leave it blank to use an excerpt from the full description.
6. Turn on **Feature on homepage** for up to three works. The selected works appear newest year first, then alphabetically within the same year. If none are selected, the first three appear automatically; if more than three are selected, only the first three selected entries appear. **View all works** includes the full collection.
7. Add photos if desired (see below), then save.

### Post lab news

1. Open **Lab news** and create an entry.
2. Enter a **News headline**, **Display date**, and **Full news description (detail page)**. Use the date picker or YYYY-MM-DD (e.g., 2027-03-02). Add a **Brief homepage summary** of about 200 characters; if blank, a short excerpt is generated.
3. Add an optional related link and link label. Add photos if desired (see below), then save.

The homepage automatically displays the dates, linked headlines, and brief summaries of the three most recent announcements. Open a headline to see the date, complete text, links, and photos; **View all lab news** shows the full list. News is sorted by date (newest first). The display date does not schedule a future release: a saved item can appear as soon as the site is published.

### Format the full description of a project, news post, or work

In the **Full description** field, use the visual editor toolbar to make text bold or italic, add headings, organize paragraphs into bulleted or numbered lists, and insert HTTPS links. You can also switch to **Source** to edit Markdown directly. Links must use complete HTTPS addresses. Photos should still be added using the dedicated **Photos** field so the featured image and slideshow work correctly. Homepage summaries remain plain text.

### Add photos to a project, news post, or work

1. Open the entry in **Research projects**, **Lab news**, or **Works** on `editorial`.
2. Under **Photos (optional)**, add an item. Use **Photo** to select from the media library or upload an approved image. Use descriptive filenames and reasonably sized images.
3. Enter a short **Image description (alt text)** describing what the image conveys. Add a **Caption** if useful.
4. Repeat for each picture. For projects, turn on **Use as featured photo** for one picture only. For news and works, use **Show first in detail gallery** to select the opening picture. If no picture is marked, the first uploaded image is used; if several are marked, the first marked picture wins.
5. Save the entry. Only project cards show a featured image (after the title, brief summary, and View details). Under **Featured thumbnail framing**, choose **Whole image** for a figure or poster, or **Fill frame** for a center-cropped photograph. The responsive thumbnail uses a consistent 16:10 frame. News and works show photos only on their detail pages. All detail pages show complete images in a manual slideshow (selected picture first), without cropping. A post with no photos shows no placeholder.
6. To see how the photos will look before publication, ask Dr. Hao for a preview. Administrators can use the preview steps in Section 4.

Only upload photos with permission for public use. Do not delete an image from Media while any entry still uses it. Removing a photo from an entry does not require deleting the media file.

### Update the homepage, contact, recruitment, or FAQ

- Open **Lab introduction and contact**. Edit the relevant field: the homepage headline/introduction, Research introduction, Works introduction, Join the lab text, or another assigned field. Leave other fields intact. Institution and public contact changes require administrator review.
- To add a recruitment notice, use **Current opportunity** and (optionally) **Opportunity link**. To remove it when the opportunity closes, clear both fields and save. A blank opportunity hides that section on the website.
- Open **Prospective student FAQ** for the questions and answers. Edit the appropriate entry or use the form's list controls to add or remove a question. Save the file after reviewing both the question and answer.

The contact section links to the lab's email. It does not accept applications or collect participant or applicant information directly.

## 4. Reviewing and publishing: admin guide

Do not skip the review step. Check that all pending edits are authorized, and check the entire list of changes, not just the last editor's item. Student editors should stop after saving and notifying the administrator.

### Step A: Review and test

1. Open [Compare editorial with main](https://github.com/psychand/psychand.github.io/compare/main...editorial). Confirm the **base** (destination) is `main`, and the **compare** (source) is `editorial`.
2. If an open editorial-to-main pull request already exists, use the [Pull requests list](https://github.com/psychand/psychand.github.io/pulls) to open it instead. Otherwise, choose **Create pull request**, give it a descriptive title (e.g., “January lab updates”), and create the request.
3. Open **Files changed** in the pull request. The green lines show additions and red lines show removals. Review text, dates, links, photos and recruitment details; make sure no unintended files or code were changed. If there are problems, ask the appropriate editor to fix them on `editorial`. The open request updates as new commits arrive.
4. In **Conversation** or **Checks**, wait for the build called **Preview check or publish lab site / build**. The check should pass before merging. The deployment job is intentionally skipped for pull requests; passing checks produce a downloadable preview, not a separate public website.
5. If desired, run a test from the [workflow page](https://github.com/psychand/psychand.github.io/actions/workflows/pages.yml) using the `editorial` branch. This checks the draft without publishing. You can also see what the edited site will look like without merging:

   - On the workflow page select **Run workflow**, choose `editorial`, then select **Run workflow** again.
   - Open the newest run and wait for **build** to pass. **deploy** is intentionally skipped.
   - Under **Artifacts**, download **hand-lab-preview**. Extract the entire ZIP to a folder (do not open the preview directly inside the ZIP). Open **index.html** in your browser; links, detail pages and photos work from the extracted folder.
   - Repeat after saving more CMS changes to see the latest draft. The preview is a snapshot and expires after seven days.

If GitHub shows no differences between the branches, there is nothing to merge. If the build fails, do not merge yet; follow [troubleshooting](#5-troubleshooting-and-undoing-changes).

### Step B: Merge approved changes

1. In the pull request, confirm that all checks have passed, the approved changes are complete, and GitHub indicates there are no conflicts.
2. Select **Merge pull request**, then **Confirm merge**. Prefer a regular merge commit for these long-lived branches; do not routinely squash or rebase editorial changes.
3. Confirm the pull request shows **Merged**. **Do not delete `editorial`**. It is our permanent editing branch.

### Step C: Publish the approved website

1. Open [Preview check or publish lab site](https://github.com/psychand/psychand.github.io/actions/workflows/pages.yml).
2. Choose **Run workflow**. In the branch menu, select **`main`**. Click **Run workflow** again to start it.
3. Open the new run at the top of the list. Wait for both **build** and **deploy** to succeed. It may take a few minutes. A successful editorial run alone does not publish!
4. Open the deployment link or the [live website](https://psychand.github.io/). Refresh it (Ctrl+Shift+R on Windows or Cmd+Shift+R on Mac; a private browsing window can also help).
5. Check the specific section(s) you changed, including links and images. On a narrow screen or phone, verify that the page still looks good.

> A README-only change does not require republishing the website because the README is not part of the generated page. It still needs review and merging.

## 5. Troubleshooting and undoing changes

### Pages CMS says “Access denied” or the project is missing

- Double-check the invited email address or your GitHub account, the owner `psychand`, and repository `psychand.github.io`.
- Ask the administrator to confirm the invitation or GitHub access, and check that the Pages CMS GitHub App is installed for this repository. The live website can be visible even when editing access is unavailable.
- If the menu or content looks out of date, refresh the browser and reopen the project on the intended branch. Avoid saving a stale form after a schema change.

### A build check is red or publishing fails

1. Go to the [Actions page](https://github.com/psychand/psychand.github.io/actions) and open the failed run for the relevant branch or pull request. Open **build** (or **deploy**, if that is the failed job) and expand the failed step. Look for the first useful error.
2. Common content mistakes:
   - Required fields are incomplete, or links lack a valid `https://` address.
   - A news date is invalid, a work's year is not a number, or a profile has a group outside the permitted list.
   - An image was deleted, moved or renamed without updating the entry that uses it, or saved under an unsupported format. Media subfolders are supported; reselect moved images in their entries.
3. If a content field was renamed or removed in CMS configuration, the website may still expect its original internal name. An error such as `KeyError: 's_...'` often points to that mismatch. Ask the technical maintainer to update the CMS schema, data, build and tests consistently. Do not disable the tests to get a green check.
4. Fix the underlying problem on `editorial`. If a pull request is open, a new save normally triggers another check. Re-running a failed job without correcting a file tests the same old code again. Once a corrected version is merged, start a **new** publishing run on `main`.
5. If the problem is in the deployment configuration or permissions rather than content, contact the owner. Do not repeatedly click Publish or change hosting settings at random.

### GitHub will not let me save to main or merge

- If a save to `main` fails with a repository rule message such as `GH013`, keep a copy of your unsaved text, switch to `editorial`, reopen the entry, and check the latest version before saving there. Notify Dr. Hao so he can review the change and handle the pull request. Keep the protection on `main` in place.
- **Required check pending / Expected:** open the pull request's **Checks** tab. Confirm it targets `main`, wait for the latest build, and check [Actions](https://github.com/psychand/psychand.github.io/actions) if no run appears. A new commit or update to the pull request may trigger the required check. An administrator should verify that the rule requires the **build** check, not **deploy**, which is skipped before merging.
- **Review required:** ask an eligible administrator to review the request if approvals are required. GitHub does not let authors approve their own pull requests. A sole administrator can use the recommended zero required approvals while still reviewing the changes and waiting for the build.
- **Branch is out of date:** if strict up-to-date checks are enabled, use **Update branch** on a conflict-free pull request, then wait for the checks again. If conflicts appear, follow the next section.
- If the request is still blocked after all checks pass, inspect the explanation in the merge box and the [repository rulesets](https://github.com/psychand/psychand.github.io/settings/rules). Do not turn off protections just to bypass a failed test. See [GitHub's ruleset reference](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/available-rules-for-rulesets).

### GitHub reports a merge conflict

This means the same part of a file may have been changed differently on both branches. Do not delete or reset the editorial branch. Ask the maintainer to compare both versions, combine the intended changes, and rerun the checks.

### The live website has not changed

- Confirm the edit was saved on `editorial`, the pull request was merged to `main`, and a new workflow run was started on `main`.
- Check that **both** build and deploy finished successfully on the latest approved version.
- Refresh the live page or open it in a private browsing window. Browser caches or deployment delays can briefly show a previous version.

### An incorrect change was saved or published

GitHub keeps a history of saved changes. Before publishing, correct the relevant fields in Pages CMS and save again. If an error is already live, make the correction through the same editorial → review → publish process. For a larger mistake, ask the administrator to inspect [commit history](https://github.com/psychand/psychand.github.io/commits/main/) and [revert an appropriate pull request](https://docs.github.com/en/pull-requests/how-tos/merge-and-close-pull-requests/reverting-a-pull-request) after checking the impact on later changes. Never overwrite unrelated work or erase Git history as a routine fix. Accidentally uploaded confidential material requires immediate notice to the owner; deleting it from a page alone does not remove it from public history.

## 6. Website administration and semester maintenance

### Invite or remove student editors

**Before inviting anyone**

- Invite students through Pages CMS. They need no GitHub account or repository write access. Check [GitHub access](https://github.com/psychand/psychand.github.io/settings/access) for existing direct or team permissions. In [Rulesets](https://github.com/psychand/psychand.github.io/settings/rules), confirm that `main` requires a pull request and a passing `build` check with no CMS bypass.
- Free collaborators can edit all content and media exposed by `.pages.yml` and can rename and delete items by default. The lab asks them to edit only assigned posts on `editorial`. Enforcing branch or collection limits per person requires Pro. Keep publishing in GitHub because collaborators can run [actions added to the CMS](https://pagescms.org/docs/configuration/actions/) by default.

**Onboarding**

1. Open the [HAND Lab CMS project](https://app.pagescms.org/github/psychand/psychand.github.io/editorial) as a manager. Select **Collaborators** → **Invite collaborator** and invite each approved editor at their own email address.
2. Send the editor the link in Section 2 and agree on one post to start with. Walk them through signing in with the invited address, confirming `editorial`, and saving one small, approved change.
3. [Compare `editorial` with `main`](https://github.com/psychand/psychand.github.io/compare/main...editorial) to verify the change. A merge includes every pending edit on `editorial`. If any post is unfinished, pause the merge and check with its editor.

**When an editor leaves**

- Collect any unfinished work, remove the editor under **Collaborators**, and confirm their name is gone. Access continues until the editor leaves or a manager removes them.
- Check GitHub access separately, including team membership. Remove any website permissions they no longer need. Review pending changes on `editorial` with the next editor. Past commits remain in the repository.

See the official [Pages CMS collaborator guide](https://pagescms.org/docs/guides/collaborators/), [roles and permissions](https://pagescms.org/docs/guides/roles/), and the repository's [Settings](https://github.com/psychand/psychand.github.io/settings).

### Protect the main branch (administrator only)

A branch ruleset enforces the review process described in this handbook. It blocks direct commits to the approved branch without interfering with routine edits to `editorial`. This is particularly useful when Pages CMS collaborators can choose either branch. The repository is public, so GitHub's branch rulesets are available even on GitHub Free.

To create or verify the recommended rule:

1. Open [Settings → Rules → Rulesets](https://github.com/psychand/psychand.github.io/settings/rules). If a rule already targets `main`, review that rule instead of creating a duplicate.
2. Choose **New ruleset → New branch ruleset**. Name it `Protect main` and set enforcement to **Active**.
3. Under **Target branches**, include the default branch (`main`) only. Leave the bypass list empty; do not grant Pages CMS a bypass.
4. Enable **Restrict deletions**, **Block force pushes**, **Require a pull request before merging**, and **Require status checks to pass**.
5. For now, set the number of approvals to **0** if the lab director is the sole administrator. Require an independent approval when another eligible reviewer is available.
6. Under **Add checks**, search for `build` and select the GitHub Actions check associated with **Preview check or publish lab site**. Do not require `deploy` before merging; it runs only during publication. Leave **Require branches to be up to date before merging** unchecked for the simpler editorial workflow.
7. Leave **Restrict updates**, **Require linear history**, and other rules off unless needed. Create or save the ruleset, and verify that its target and active status are correct.

Try saving an approved change on `editorial`, then check the pull request for the required build status. Only administrators with GitHub write access should merge and run the publishing workflow. Protecting the branch does not itself control who can click Run workflow, so student editors should use Pages CMS collaborator access, not GitHub write access.

If a rule prevents a normal merge, consult [troubleshooting](#github-will-not-let-me-save-to-main-or-merge) above and [GitHub's ruleset setup guide](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/creating-rulesets-for-a-repository).

### Keep the branches in sync

After an editorial-to-main merge, both may have identical content even if GitHub says one is a commit behind (the merge commit is recorded on main). If a maintainer merges a separate, approved fix into `main`, bring that fix into `editorial` before further content editing. Use a pull request with **base `editorial` and compare `main`**, inspect the differences, and merge if safe. If GitHub indicates conflicts, reconcile them rather than replacing the editorial branch. Never discard active student edits to make the histories match.

For a temporary review branch created for a technical task, deletion after a successful merge is fine once its changes are incorporated. Keep both `main` and `editorial`.

### At the start or end of each semester

- Review member roles, biographies, photos and alumni status.
- Check project summaries and new research outputs; update broken links and add approved news.
- Review recruitment notices, FAQ and contact information; remove expired opportunities.
- Review the Pages CMS collaborator list and GitHub access. Confirm who is responsible for each active post.
- Review and publish the changes; verify the site on desktop and mobile.

## 7. Technical reference

This section is mainly for the repository owner or a technical maintainer. Normal CMS edits do not require editing these files.

- [`content/site.json`](content/site.json): homepage and site-wide text.
- [`content/people/`](content/people), [`content/projects/`](content/projects), [`content/works/`](content/works), [`content/news/`](content/news), and [`content/faq.json`](content/faq.json): editable entries.
- [`media/`](media): public image assets.
- [`.pages.yml`](.pages.yml): defines what the CMS displays and which files and fields it writes. Each branch has its own copy.
- [`page.html`](page.html) and [`styles.css`](styles.css) control layout and design.
- Keep [`hand-logo.png`](hand-logo.png) as the original. The build copies [`hand-logo-web.png`](hand-logo-web.png) (173 × 224 pixels) into the preview and published site for all pages to share.
- [`build.py`](build.py): reads content and creates the site; [`tests/test_build.py`](tests/test_build.py): automated checks.
- [`.github/workflows/pages.yml`](.github/workflows/pages.yml): test and publication process. Hosting is configured to use GitHub Actions in [Settings → Pages](https://github.com/psychand/psychand.github.io/settings/pages).

Changing a CMS **label** (the words people see in the form) is different from changing its internal **name**, path, or field type (what the code reads). For routine wording changes, edit only the relevant content or display label. Internal changes need corresponding updates to stored content, the renderer, template and tests wherever applicable; make and test them on `editorial` before merging. This helps prevent the build failures caused by a field name mismatch.

### Optional local preview and testing

If you need to see a draft instead of just checking GitHub's automated test results, open [editorial in GitHub](https://github.com/psychand/psychand.github.io/tree/editorial). From **Code**, download the ZIP or clone the repository and check out `editorial`. Extract the ZIP if necessary. On a computer with Python 3.10 or later, open a terminal in the extracted repository folder and run:

```sh
python3 -m pip install -r requirements.txt
python3 -m unittest discover -s tests
python3 build.py
```

On Windows, try `py -3` instead of `python3` if needed. Open the resulting `dist/index.html` in a browser. The build uses a pinned Markdown parser listed in requirements.txt; install it with the command above before running a local build. Keep the entire `dist` folder together so photos are available. Rebuild after each local edit. Do not upload the generated `dist` folder; the workflow generates it from the source.

### Useful documentation

- [Pages CMS: edit content](https://pagescms.org/docs/guides/editing/) and [manage media](https://pagescms.org/docs/guides/media/)
- [Pages CMS: how it works](https://pagescms.org/docs/how-it-works/) and [connect GitHub](https://pagescms.org/docs/guides/connect-github/)
- [GitHub: create a pull request](https://docs.github.com/en/pull-requests/how-tos/create-pull-requests/creating-a-pull-request)
- [GitHub: manually run a workflow](https://docs.github.com/en/actions/how-tos/manage-workflow-runs/manually-run-a-workflow)
- [GitHub Pages: custom publishing workflows](https://docs.github.com/en/pages/getting-started-with-github-pages/using-custom-workflows-with-github-pages)

## Licensing

The website software and its technical documentation are available under the [MIT License](LICENSE). This covers the reusable site templates, CSS, build and test code, and GitHub Pages and Pages CMS configuration.

The MIT grant does **not** cover the HAND Lab name or logo, institutional names, marks or branding, profile photos or other images supplied for the site, or editorial content such as bios, project descriptions, works listings, news, and recruitment copy. Site content stored in `content/` and assets added to `media/` are not part of the MIT-licensed software. No trademark license is granted. Materials remain subject to their respective rights; third-party papers, data, and other linked resources retain their own terms. Public access to the site or repository is not permission to reuse those materials beyond any rights you already have.
