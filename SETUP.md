# Install the redesigned profile

1. Extract this ZIP and copy **all contents** into the root of the existing `wahabsamii/wahabsamii` repository, overwriting the old README.md, workflow and statistics script. Include `.github`, `assets`, and `scripts`. Do not upload the enclosing directory.
2. Commit and push to the default branch (`main` for this profile). If using GitHub's web uploader, use the GitHub file editor or Git locally for hidden `.github` files.
3. Open Actions → Refresh profile assets → Run workflow → main → Run workflow. Enable Actions if prompted. If push is blocked, verify repository workflow permissions and default-branch protection. The workflow explicitly requests `contents: write`.
4. Open https://github.com/wahabsamii. The hero GIF, technology panel and activity fallback images work immediately. Real statistics and contribution animations replace the fallback images after a successful workflow run. No output branch or external image server is used by the README.

## Updating an existing local clone (PowerShell or terminal)

After copying the extracted files into the clone, run:

```sh
git status
git add README.md SETUP.md assets scripts/generate_stats.py .github/workflows/profile.yml
git commit -m "Redesign GitHub profile with local animated assets"
git push origin main
```

If the old `output` branch exists, it is no longer referenced; you do not need to delete it. Remove any duplicate old profile-refresh workflows if you created them under another filename. Do not delete unrelated workflows or repositories.

## Notes

- GIF animation and stack PNG are committed assets; GitHub may respect reduced-motion preferences.
- GitHub Actions uses the repository-provided token and Platane/snk to generate live activity. An external generation failure preserves the existing image; the workflow reports the failure.
- The stats card counts public repositories, public non-fork repository stars, followers, and original public repositories; it does not invent private statistics.
- No personal access token is needed for the intended configuration. Workflow restrictions or protected branches may require configuration.
- Local files and workflow syntax were validated; a live GitHub Actions run has not been performed.
