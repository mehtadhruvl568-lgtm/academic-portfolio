# Dhruv Mehta — Academic portfolio

[Public website](https://mehtadhruvl568-lgtm.github.io/academic-portfolio/)

## Separate visual editor

[Open Portfolio Studio](https://mehtadhruvl568-lgtm.github.io/academic-portfolio/editor/). Use a fine-grained token limited to this repository with Contents: Read and write. The editor checks the signed-in token owner through GitHub's API, keeps the token only in memory, and writes the profile and selected uploaded media when you click Save & publish. Never submit tokens in chat. The public site automatically rebuilds on saved commits. Uploaded files and profile edits are publicly accessible and remain in Git history. You may revoke your token in GitHub settings at any time.

## Alternative GitHub workflow editor without writing code

1. Sign in to the owner GitHub account and open the [Portfolio editor](https://github.com/mehtadhruvl568-lgtm/academic-portfolio/actions/workflows/portfolio.yml).
2. Select **Run workflow**, branch **main**, and operation **save**.
3. Pick section. For name, role, tagline, affiliation, bio, photo, background, theme or cv, enter the new text or file path in the **value** field.
4. For education, research, projects, publications, awards, teaching, team, contact or links, enter the title, subtitle, description (value) and link. Matching title replaces an existing entry; use existing_title to rename. For deletion choose remove and enter title; for a scalar that supports removal leave title blank.
5. Click **Run workflow**. Wait for success, then refresh the public site. Save changes are committed in Git history and deployed to the public site. Public entries and workflow activity are visible; do not enter sensitive/private details.
6. To add a photo, CV PDF or background, use [Upload files](https://github.com/mehtadhruvl568-lgtm/academic-portfolio/upload/main/site) to upload it into site/. Then choose photo, background or cv and put its filename in value. You can instead enter an HTTPS link. Only upload files you want public.
7. Supported theme names: waterfront, forest, burgundy, midnight. The custom background can be changed independently.

The editor runs in the repository's owner-authenticated GitHub Actions UI. Its edit handler rejects non-owner actors. No credentials are embedded in the Pages website.

## Photo credit
[Matterhorn and Stellisee in Twilight](https://commons.wikimedia.org/wiki/File:Matterhorn_and_Stellisee_in_Twilight.jpg) by Michael Kuhn, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). 1280px Wikimedia thumbnail, displayed with a dark overlay.
