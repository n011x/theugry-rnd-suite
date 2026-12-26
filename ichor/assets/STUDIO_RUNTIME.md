# Existing production/runtime armor PNG — Studio dependency
GitLab Studio: [source directory at verified revision](https://gitlab.zvenir.tech/theugry/studio/-/tree/365d5bce6b3a88c4b4a1930a8f210fd1c07b1376/ichor-mod/src/main/resources/assets/theugry_ichor/textures/armor). File tree located and verified, actual download blocked in this environment; binary bytes are NOT included. Studio is expected to be available to the actual Common/Studio agents. Do not recreate existing masks from atlas. 
```bash
python3 scripts/import_studio_ichor_assets.py --studio /path/to/studio
```
Run from suite root using an authorized local Studio checkout containing revision 365d5bce6b3a88c4b4a1930a8f210fd1c07b1376. It reads (never edits) source using git show, validates PNG/IHDR 1024x1024, writes all ten files and a SHA-256 manifest to ignored ichor/assets/studio-runtime/. Existing different bytes fail closed; review before any new revision.
- awakened_ichorcloth_armor_full.png, _channels.png, _core.png, _eyes.png, _glowmask.png, _matrix.png
- ichorcloth_armor_full.png, _core.png, _eyes.png, _glowmask.png
Compare with current checkout and actual renderer; a location or PNG is not proof of compatible channel semantics. If commit is not present, use existing authorized git fetch process or report blocker; do not silently use latest or recreate.
