# Public versioning policy

## Initial release identity

The product name is **AI Development Workflow**. Human-facing headings, plugin display names and agent metadata use that plain name without a version suffix.

The initial public release tag is `2.0`. It is the concise public release presentation and does not alter the source and package machine version.

## Machine package identity: 2.0.0

The initial source and package SemVer is `2.0.0`. Keep `VERSION`, both plugin manifest `version` fields, the `2.0.0` changelog key and package-content metadata aligned.

The canonical builder derives archive filenames from `VERSION`; it must not hardcode the public release label. Display identity and machine identity are separate contracts: a plain product heading does not need SemVer, and a correct display name never excuses a mismatched manifest or package version.

## Next machine patch

The next machine package release is `2.0.1`, followed by later `2.0.x` patches. Do not reuse a published machine version, change the `2.0` major/minor line or create a different public label unless the owner explicitly requests it.

Before preparing a release, compare the current source, tags and published releases. A proposed title is publication metadata, not the active source version, and a prepared candidate is not a published release.

Schema versions, protocol revisions and independently versioned integrations are separate identifiers. Preserve them unless their own contract is deliberately changed; never apply a global version substitution. Validate generated archives and their machine version fields before authorized publication.
