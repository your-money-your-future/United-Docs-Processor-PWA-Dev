# United Docs Processor — Cbus desktop PWA

This is the installable, offline-capable Cbus edition. The existing web processor remains a separate application. The installed app uses this repository's unchanged GitHub Pages address and manifest identity.

- The PWA keeps blank forms and application assets in a verified local cache.
- Completed PDFs use the browser's normal download location with existing filenames. Member inputs and generated files are not stored in the PWA cache. There is no OneDrive integration.
- The app checks for a published release at startup and when connectivity returns. Failed updates preserve the last complete release. Mapping changes take effect after reopening.
- The current and previous releases are retained; older caches may be removed at a fresh launch when no other app window is open.
- Workplace approval and approved local storage are required before processing actual member information. Browser site data removal or managed browser policies can remove cached forms.

## Publishing document changes

The original United Docs Processor is the authoritative source for approved form templates and mappings. When its weekly review publishes changes, apply the same validated changes to this repository, retaining the offline template-fetch integration, then run `python3 tools/build-release.py` and commit the updated assets and manifest together. The installed PWA will obtain the new release automatically at its next successful synchronisation. A separate automatic repository-to-repository publication process is not currently configured.

Do not upload completed PDFs, member details or other personal data to either repository.
