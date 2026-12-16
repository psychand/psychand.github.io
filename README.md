# HAND Lab website

A static site for Tarleton State University’s Human Attention Network & Dynamics (HAND) Lab. Python renders the site from editable content files; no RStudio, database, package install, or website account is needed to view the built site. Routine editing is done in Pages CMS.

## Review before launch

- Confirm the homepage, research descriptions, and contact wording. The name and logo were supplied by the lab director. The initial bio and affiliation are based on the [Tarleton faculty directory](https://www.tarleton.edu/psychology/people/) and [Han Hao’s academic website](https://hanhao23.github.io/). The draft includes no unverified roster, headshots, vacancies, or announcements.
- Approve member names, bios and photos before uploading. Use the institutional address and do not put private materials into the website repository, including on non-publishing branches of a public repository.
- Choose the repository owner for continuity. A lab organization is preferable to a departing student’s account. Check the institution’s public website and branding rules before launch.

## One-time setup for the owner

1. Create a **new** repository for the lab, separate from the existing academic site. Put the source files at the repository root, including the hidden `.pages.yml` and `.github` files. Use `main` as the default branch. This package has not been published. Review GitHub’s [visibility requirements](https://docs.github.com/en/pages/getting-started-with-github-pages/what-is-github-pages) before selecting the repository visibility.
2. In repository **Settings → Pages**, select **GitHub Actions** as the source. The included workflow builds on pull requests but deploys **only** when a maintainer runs it manually from `main` in the Actions tab. Add repository branch and environment protections if your GitHub plan supports them.
3. For review before changes reach `main`, create an `editorial` branch from `main`. In [Pages CMS](https://app.pagescms.org/), sign in with GitHub, install the GitHub app for **this repository only**, and open the `editorial` branch. Invite editors by email and test one editor account before inviting the rest. Ask editors to check that they are on `editorial` before saving. Branch-specific CMS permissions are plan-dependent; verify them if you need to enforce access to that branch only. Test a sample bio, project and news post and then remove those test entries.
4. To publish, review the editorial changes in a pull request to `main`. After merging, go to **Actions → Preview check or publish lab site → Run workflow**, choose `main`, and open the site link in the successful deployment. Keep editorial in sync with main without overwriting pending edits. Review and publishing are not part of the student editing workflow.

See the [Pages CMS collaborator guide](https://pagescms.org/docs/guides/collaborators/) and [GitHub Pages workflow guide](https://docs.github.com/en/pages/getting-started-with-github-pages/using-custom-workflows-with-github-pages).

## Routine editing for lab members

1. Open the Pages CMS invitation and sign in. Confirm you’re editing the `editorial` branch.
2. Pick **People**, **Research projects**, **Publications and research materials**, **Lab news**, **Prospective student FAQ**, or **Lab introduction and contact**. Open an existing entry or create a new one, complete the fields, and save.
3. For a bio, choose its group and use only an approved headshot, or leave it blank. To move someone off the current roster without deleting their record, change their group to **Alumni**. For news, enter a display date and a short announcement; the date controls sort order, not scheduling.
4. In **Publications and research materials**, add a paper link, a short summary, and optionally a link to public data, code, or a poster. In **Lab introduction and contact**, use **Current opportunity** for a publicly approved recruiting notice; clear that field when the notice expires. Leaving it blank hides the entire notice. The fields do not create an application form or collect personal information.
5. Tell the designated reviewer that the changes are ready. Saving updates the repository’s selected branch; it does not publish the site.

## Local preview and checks

From the source folder, use Python 3.10 or later:

```sh
python3 -m unittest discover -s tests
python3 build.py
```

Open `dist/index.html` in a browser. Rebuild after local edits. The standalone HTML review copy works offline with the starter content; if you add photos, share the whole built folder so the media is included. The reusable site files and data stay in the repository.

## Licensing

The website software and its technical documentation are available under the [MIT License](LICENSE). This covers the reusable site templates, CSS, build and test code, and GitHub Pages and Pages CMS configuration.

The MIT grant does **not** cover the HAND Lab name or logo, institutional names, marks or branding, profile photos or other images supplied for the site, or editorial content such as bios, project descriptions, publications listings, news, and recruitment copy. Site content stored in `content/` and assets added to `media/` are not part of the MIT-licensed software. No trademark license is granted. Materials remain subject to their respective rights; third-party papers, data, and other linked resources retain their own terms. Public access to the site or repository is not permission to reuse those materials beyond any rights you already have.
