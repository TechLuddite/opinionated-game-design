# Public release checklist

Prepare the public source and the Pages artifact separately. A private build or a passing check does not publish either one.

## Review the source

1. Decide on reuse terms for the original text, data and code. Add the approved license in `LICENSE` and document any exceptions. Third-party titles identify examples. Keep third-party code, artwork and transcripts out of the distribution.
2. Check the evidence and review criteria in [README.md](README.md). Compare the credited releases with their notes. Check each claim against the named source. Record any unrun experiments and retain their unaudited labels. Do not present a proposed playtest as a result.
3. Review `git ls-files` and the history intended for publication, including author metadata, private paths and source rights. Use a reviewed source snapshot with approved public authorship for the first public commit. Keep the existing private Git history out of the public repository. Exclude generated databases, browser profiles, private search captures and generated installation manifests. The pack manifest generated under `build/pack` contains absolute local paths.
4. Run the site build and checks from [README.md](README.md) on a clean checkout. Test both collections, an empty search, a game name and a narrow viewport. Check the approved source revision again before making a public mirror.

## Check the optional pack

The compatibility baseline is Opinionated AI main at `01306143f04bdbd2113ae9358b7564589ffd6f94`. Merge 1 changed UI density and ignore rules. Merge 2 added installed skill auditing and user pack operations. Merge 3 added the installed-skill audit UI, observed drift diff and README visuals. Merge 4 polished documentation and metadata and added a CI workflow. All preserved the corpus schema and render interface.

Use the optional pack commands in the README with a matching checkout. Check the engine revision with `git -C ../opinionated-ai rev-parse HEAD`. Confirm that `git -C ../opinionated-ai status --porcelain` prints nothing. The pack script records the game-design checkout's HEAD, so build release output only from a clean source tree. Check search in both collections. Expect B002 for Celeste and the late takeoff record for the troubleshooting lookup. Local observations and machine overrides belong in the user's local database.

The engine checkout requires separate access. The Pages workflow never fetches it. Leave the generated installer and the engine out of public artifacts until their distribution is reviewed.

## Publish Pages after public release approval

1. On the approved public repository, select GitHub Actions under Settings, Pages, Build and deployment. Check the `github-pages` environment permits deployment from `main`.
2. Confirm the reviewed commit is at the tip of main and the repository contains the approved license. Pull requests and pushes only build and check the site.
3. Run the guide workflow manually on `main` with `publish` enabled. Only `build/site` goes into the Pages artifact. Check the deployment URL from the run, a direct design link and a troubleshooting link under the project prefix.
4. To restore an earlier site, revert the relevant changes through review and approve the resulting main revision.
