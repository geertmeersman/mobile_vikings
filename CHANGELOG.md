# Changelog

## [v3.5.1](https://github.com/geertmeersman/mobile_vikings/tree/v3.5.1) (2026-12-14)

[Full Changelog](https://github.com/geertmeersman/mobile_vikings/compare/v3.5.0...v3.5.1)

**Closed issues:**

- 2FA [\#292](https://github.com/geertmeersman/mobile_vikings/issues/292)

**Merged pull requests:**

- fix: mobile\_platform null after OAuth2 switch causes auth failure [\#309](https://github.com/geertmeersman/mobile_vikings/pull/309) ([geertmeersman](https://github.com/geertmeersman))

## [v3.5.0](https://github.com/geertmeersman/mobile_vikings/tree/v3.5.0) (2026-12-14)

[Full Changelog](https://github.com/geertmeersman/mobile_vikings/compare/v3.4.1...v3.5.0)

**Merged pull requests:**

- feat: add OIDC OAuth2 login support for Mobile Vikings [\#308](https://github.com/geertmeersman/mobile_vikings/pull/308) ([geertmeersman](https://github.com/geertmeersman))

## [v3.4.1](https://github.com/geertmeersman/mobile_vikings/tree/v3.4.1) (2026-12-11)

[Full Changelog](https://github.com/geertmeersman/mobile_vikings/compare/v3.4.0...v3.4.1)

**Merged pull requests:**

- fix: use MOBILE\_VIKINGS constant as manufacturer instead of NAME [\#307](https://github.com/geertmeersman/mobile_vikings/pull/307) ([geertmeersman](https://github.com/geertmeersman))

## [v3.4.0](https://github.com/geertmeersman/mobile_vikings/tree/v3.4.0) (2026-12-11)

[Full Changelog](https://github.com/geertmeersman/mobile_vikings/compare/v3.3.1...v3.4.0)

**Merged pull requests:**

- feat: add lovelace cards and beta release workflow [\#306](https://github.com/geertmeersman/mobile_vikings/pull/306) ([geertmeersman](https://github.com/geertmeersman))
- fix: set minimum HA version 2026.12.0 in manifest, remove VERSION file [\#305](https://github.com/geertmeersman/mobile_vikings/pull/305) ([geertmeersman](https://github.com/geertmeersman))

## [v3.3.1](https://github.com/geertmeersman/mobile_vikings/tree/v3.3.1) (2026-12-08)

[Full Changelog](https://github.com/geertmeersman/mobile_vikings/compare/v3.3.0...v3.3.1)

**Merged pull requests:**

- fix: replace deprecated UNDEFINED with Undefined from homeassistant.helpers.typing [\#304](https://github.com/geertmeersman/mobile_vikings/pull/304) ([geertmeersman](https://github.com/geertmeersman))
- build\(deps\): bump github/codeql-action from 4.39.4 to 4.39.5 [\#303](https://github.com/geertmeersman/mobile_vikings/pull/303) ([dependabot[bot]](https://github.com/apps/dependabot))
- build\(deps\): bump github/codeql-action from 4.39.3 to 4.39.4 [\#302](https://github.com/geertmeersman/mobile_vikings/pull/302) ([dependabot[bot]](https://github.com/apps/dependabot))
- build\(deps\): bump github/codeql-action from 4.39.1 to 4.39.3 [\#301](https://github.com/geertmeersman/mobile_vikings/pull/301) ([dependabot[bot]](https://github.com/apps/dependabot))
- ci: combine PR workflows into single pr.yml [\#300](https://github.com/geertmeersman/mobile_vikings/pull/300) ([geertmeersman](https://github.com/geertmeersman))
- chore: remove redundant DISCORD\_WEBHOOK from step-level env [\#299](https://github.com/geertmeersman/mobile_vikings/pull/299) ([geertmeersman](https://github.com/geertmeersman))
- fix: use env var for Discord webhook conditional [\#298](https://github.com/geertmeersman/mobile_vikings/pull/298) ([geertmeersman](https://github.com/geertmeersman))
- chore: remove Discord references from README [\#297](https://github.com/geertmeersman/mobile_vikings/pull/297) ([geertmeersman](https://github.com/geertmeersman))
- chore: skip Discord notification if webhook secret is not set [\#296](https://github.com/geertmeersman/mobile_vikings/pull/296) ([geertmeersman](https://github.com/geertmeersman))

## [v3.3.0](https://github.com/geertmeersman/mobile_vikings/tree/v3.3.0) (2026-10-27)

[Full Changelog](https://github.com/geertmeersman/mobile_vikings/compare/v3.2.2...v3.3.0)

**Closed issues:**

- Download error [\#291](https://github.com/geertmeersman/mobile_vikings/issues/291)

**Merged pull requests:**

- fix: MFA not yet supported by Mobile Vikings API [\#295](https://github.com/geertmeersman/mobile_vikings/pull/295) ([geertmeersman](https://github.com/geertmeersman))
- build\(deps\): bump github/codeql-action from 4.39.0 to 4.39.1 [\#294](https://github.com/geertmeersman/mobile_vikings/pull/294) ([dependabot[bot]](https://github.com/apps/dependabot))
- feat: add MFA support to config flow [\#293](https://github.com/geertmeersman/mobile_vikings/pull/293) ([geertmeersman](https://github.com/geertmeersman))
- fix: add maintainer badges and full changelog link to release template [\#290](https://github.com/geertmeersman/mobile_vikings/pull/290) ([geertmeersman](https://github.com/geertmeersman))
- fix: get version from draft release instead of semver-action [\#289](https://github.com/geertmeersman/mobile_vikings/pull/289) ([geertmeersman](https://github.com/geertmeersman))

## [v3.2.2](https://github.com/geertmeersman/mobile_vikings/tree/v3.2.2) (2026-10-23)

[Full Changelog](https://github.com/geertmeersman/mobile_vikings/compare/v3.2.1...v3.2.2)

**Merged pull requests:**

- fix: let release-drafter determine version via semver-increment, remove semver-action [\#288](https://github.com/geertmeersman/mobile_vikings/pull/288) ([geertmeersman](https://github.com/geertmeersman))
- fix: add Release prefix to release name template [\#287](https://github.com/geertmeersman/mobile_vikings/pull/287) ([geertmeersman](https://github.com/geertmeersman))
- fix: migrate release-drafter to new format, remove deprecated version-resolver [\#286](https://github.com/geertmeersman/mobile_vikings/pull/286) ([geertmeersman](https://github.com/geertmeersman))
- fix: add semver-increment patch to Maintenance and Documentation categories [\#285](https://github.com/geertmeersman/mobile_vikings/pull/285) ([geertmeersman](https://github.com/geertmeersman))
- chore: only trigger release drafter on custom\_components changes [\#283](https://github.com/geertmeersman/mobile_vikings/pull/283) ([geertmeersman](https://github.com/geertmeersman))
- chore: update release drafter template, remove beta release and dev-current workflows [\#282](https://github.com/geertmeersman/mobile_vikings/pull/282) ([geertmeersman](https://github.com/geertmeersman))
- feat: add workflow to auto-label PRs without custom\_components changes as skip-changelog [\#281](https://github.com/geertmeersman/mobile_vikings/pull/281) ([geertmeersman](https://github.com/geertmeersman))
- docs: add downloads \(latest release\) badge to README [\#280](https://github.com/geertmeersman/mobile_vikings/pull/280) ([geertmeersman](https://github.com/geertmeersman))
- chore: add local brand assets [\#279](https://github.com/geertmeersman/mobile_vikings/pull/279) ([geertmeersman](https://github.com/geertmeersman))
- chore: add semver fallback for missing tags in release workflows [\#278](https://github.com/geertmeersman/mobile_vikings/pull/278) ([geertmeersman](https://github.com/geertmeersman))
- build\(deps\): bump github/codeql-action from 4.38.3 to 4.39.0 [\#277](https://github.com/geertmeersman/mobile_vikings/pull/277) ([dependabot[bot]](https://github.com/apps/dependabot))
- build\(deps\): bump github/codeql-action from 4.38.2 to 4.38.3 [\#276](https://github.com/geertmeersman/mobile_vikings/pull/276) ([dependabot[bot]](https://github.com/apps/dependabot))
- build\(deps\): bump github/codeql-action from 4.38.1 to 4.38.2 [\#275](https://github.com/geertmeersman/mobile_vikings/pull/275) ([dependabot[bot]](https://github.com/apps/dependabot))
- build\(deps\): bump github/codeql-action from 4.38.0 to 4.38.1 [\#274](https://github.com/geertmeersman/mobile_vikings/pull/274) ([dependabot[bot]](https://github.com/apps/dependabot))
- build\(deps\): bump github/codeql-action from 4.37.9 to 4.38.0 [\#273](https://github.com/geertmeersman/mobile_vikings/pull/273) ([dependabot[bot]](https://github.com/apps/dependabot))
- build\(deps\): bump github/codeql-action from 4.37.8 to 4.37.9 [\#272](https://github.com/geertmeersman/mobile_vikings/pull/272) ([dependabot[bot]](https://github.com/apps/dependabot))
- build\(deps\): bump github/codeql-action from 4.37.7 to 4.37.8 [\#271](https://github.com/geertmeersman/mobile_vikings/pull/271) ([dependabot[bot]](https://github.com/apps/dependabot))

## [v3.2.1](https://github.com/geertmeersman/mobile_vikings/tree/v3.2.1) (2026-08-19)

[Full Changelog](https://github.com/geertmeersman/mobile_vikings/compare/v3.2.0...v3.2.1)

**Merged pull requests:**

- fix: update threshold for bundle usage percentage in binary sensor logic [\#270](https://github.com/geertmeersman/mobile_vikings/pull/270) ([geertmeersman](https://github.com/geertmeersman))

## [v3.2.0](https://github.com/geertmeersman/mobile_vikings/tree/v3.2.0) (2026-08-19)

[Full Changelog](https://github.com/geertmeersman/mobile_vikings/compare/v3.1.0...v3.2.0)

**Merged pull requests:**

- docs: update README to include per-bundle sensors and usage alerts for voice and SMS [\#269](https://github.com/geertmeersman/mobile_vikings/pull/269) ([geertmeersman](https://github.com/geertmeersman))
- feat: enhance binary and sensor entities with new bundle types and alerts for RLAH - Roam Like At Home [\#268](https://github.com/geertmeersman/mobile_vikings/pull/268) ([geertmeersman](https://github.com/geertmeersman))
- build\(deps\): bump github/codeql-action from 4.37.6 to 4.37.7 [\#267](https://github.com/geertmeersman/mobile_vikings/pull/267) ([dependabot[bot]](https://github.com/apps/dependabot))
- build\(deps\): bump EndBug/add-and-commit from 10 to 11 [\#266](https://github.com/geertmeersman/mobile_vikings/pull/266) ([dependabot[bot]](https://github.com/apps/dependabot))
- build\(deps\): bump github/codeql-action from 4.37.4 to 4.37.6 [\#265](https://github.com/geertmeersman/mobile_vikings/pull/265) ([dependabot[bot]](https://github.com/apps/dependabot))
- build\(deps\): bump github/codeql-action from 4 to 4.37.4 [\#264](https://github.com/geertmeersman/mobile_vikings/pull/264) ([dependabot[bot]](https://github.com/apps/dependabot))
- build\(deps\): bump actions/stale from 10 to 11 [\#263](https://github.com/geertmeersman/mobile_vikings/pull/263) ([dependabot[bot]](https://github.com/apps/dependabot))

## [v3.1.0](https://github.com/geertmeersman/mobile_vikings/tree/v3.1.0) (2026-07-14)

[Full Changelog](https://github.com/geertmeersman/mobile_vikings/compare/v3.0.5...v3.1.0)

**Closed issues:**

- Since HA 2026.2 there is no more subscription information [\#247](https://github.com/geertmeersman/mobile_vikings/issues/247)

**Merged pull requests:**

- feat: add English translations for Mobile Vikings integration [\#262](https://github.com/geertmeersman/mobile_vikings/pull/262) ([geertmeersman](https://github.com/geertmeersman))

## [v3.0.5](https://github.com/geertmeersman/mobile_vikings/tree/v3.0.5) (2026-07-06)

[Full Changelog](https://github.com/geertmeersman/mobile_vikings/compare/v3.0.4...v3.0.5)

**Merged pull requests:**

- refactor: convert bundles to a dictionary for better access and handling [\#261](https://github.com/geertmeersman/mobile_vikings/pull/261) ([geertmeersman](https://github.com/geertmeersman))
- refactor: clean up imports and streamline default entry data initiali… [\#260](https://github.com/geertmeersman/mobile_vikings/pull/260) ([geertmeersman](https://github.com/geertmeersman))
- chore: update funding configuration and remove unused files [\#259](https://github.com/geertmeersman/mobile_vikings/pull/259) ([geertmeersman](https://github.com/geertmeersman))

## [v3.0.4](https://github.com/geertmeersman/mobile_vikings/tree/v3.0.4) (2026-06-30)

[Full Changelog](https://github.com/geertmeersman/mobile_vikings/compare/v3.0.3...v3.0.4)

**Merged pull requests:**

- refactor: streamline bundle processing and enhance entity initialization [\#258](https://github.com/geertmeersman/mobile_vikings/pull/258) ([geertmeersman](https://github.com/geertmeersman))

## [v3.0.3](https://github.com/geertmeersman/mobile_vikings/tree/v3.0.3) (2026-06-30)

[Full Changelog](https://github.com/geertmeersman/mobile_vikings/compare/v3.0.2...v3.0.3)

**Merged pull requests:**

- build\(workflows\): update concurrency settings to include pull request number [\#257](https://github.com/geertmeersman/mobile_vikings/pull/257) ([geertmeersman](https://github.com/geertmeersman))
- refactor: bundle-aware sensor details & balance and alert labels now show the bundle category [\#256](https://github.com/geertmeersman/mobile_vikings/pull/256) ([geertmeersman](https://github.com/geertmeersman))
- build\(deps\): bump actions/checkout from 6 to 7 [\#255](https://github.com/geertmeersman/mobile_vikings/pull/255) ([dependabot[bot]](https://github.com/apps/dependabot))
- build\(deps\): bump actions/dependency-review-action from 4 to 5 [\#254](https://github.com/geertmeersman/mobile_vikings/pull/254) ([dependabot[bot]](https://github.com/apps/dependabot))
- build\(deps\): bump actions/github-script from 8 to 9 [\#253](https://github.com/geertmeersman/mobile_vikings/pull/253) ([dependabot[bot]](https://github.com/apps/dependabot))
- build\(deps\): bump hugo19941994/delete-draft-releases from 2.0.0 to 3.0.0 [\#252](https://github.com/geertmeersman/mobile_vikings/pull/252) ([dependabot[bot]](https://github.com/apps/dependabot))
- build\(deps\): bump EndBug/add-and-commit from 9 to 10 [\#251](https://github.com/geertmeersman/mobile_vikings/pull/251) ([dependabot[bot]](https://github.com/apps/dependabot))
- build\(deps\): bump release-drafter/release-drafter from 6 to 7 [\#250](https://github.com/geertmeersman/mobile_vikings/pull/250) ([dependabot[bot]](https://github.com/apps/dependabot))
- build\(deps\): bump actions/upload-artifact from 6 to 7 [\#249](https://github.com/geertmeersman/mobile_vikings/pull/249) ([dependabot[bot]](https://github.com/apps/dependabot))

## [v3.0.2](https://github.com/geertmeersman/mobile_vikings/tree/v3.0.2) (2026-02-05)

[Full Changelog](https://github.com/geertmeersman/mobile_vikings/compare/v3.0.1...v3.0.2)

**Closed issues:**

- Add roaming data bundle information [\#231](https://github.com/geertmeersman/mobile_vikings/issues/231)

**Merged pull requests:**

- fix: entity\_id prefix not accepted since 2026.2, fixes \#247 [\#248](https://github.com/geertmeersman/mobile_vikings/pull/248) ([geertmeersman](https://github.com/geertmeersman))
- build\(deps\): bump actions/upload-artifact from 5 to 6 [\#246](https://github.com/geertmeersman/mobile_vikings/pull/246) ([dependabot[bot]](https://github.com/apps/dependabot))

## [v3.0.1](https://github.com/geertmeersman/mobile_vikings/tree/v3.0.1) (2025-11-29)

[Full Changelog](https://github.com/geertmeersman/mobile_vikings/compare/v3.0.0...v3.0.1)

**Closed issues:**

- Error while setting up mobile\_vikings platform for sensor: 'list' object has no attribute 'items' [\#244](https://github.com/geertmeersman/mobile_vikings/issues/244)

**Merged pull requests:**

- fix \#244, to handle empty responses [\#245](https://github.com/geertmeersman/mobile_vikings/pull/245) ([myTselection](https://github.com/myTselection))
- build\(deps\): bump actions/checkout from 5 to 6 [\#243](https://github.com/geertmeersman/mobile_vikings/pull/243) ([dependabot[bot]](https://github.com/apps/dependabot))
- build\(deps\): bump actions/upload-artifact from 4 to 5 [\#242](https://github.com/geertmeersman/mobile_vikings/pull/242) ([dependabot[bot]](https://github.com/apps/dependabot))
- chore: archived ruff-actions replaced [\#241](https://github.com/geertmeersman/mobile_vikings/pull/241) ([geertmeersman](https://github.com/geertmeersman))
- fix: Update fetch-depth to enable full history for semantic versioning [\#240](https://github.com/geertmeersman/mobile_vikings/pull/240) ([geertmeersman](https://github.com/geertmeersman))
- chore\(release\): improved release workflow [\#239](https://github.com/geertmeersman/mobile_vikings/pull/239) ([geertmeersman](https://github.com/geertmeersman))
- chore: test semver calculation [\#238](https://github.com/geertmeersman/mobile_vikings/pull/238) ([geertmeersman](https://github.com/geertmeersman))
- build\(deps\): bump github/codeql-action from 3 to 4 [\#237](https://github.com/geertmeersman/mobile_vikings/pull/237) ([dependabot[bot]](https://github.com/apps/dependabot))
- build\(deps\): bump ruff from 0.13.3 to 0.14.0 [\#236](https://github.com/geertmeersman/mobile_vikings/pull/236) ([dependabot[bot]](https://github.com/apps/dependabot))
- build\(deps\): bump ruff from 0.13.2 to 0.13.3 [\#235](https://github.com/geertmeersman/mobile_vikings/pull/235) ([dependabot[bot]](https://github.com/apps/dependabot))
- build\(deps\): bump ruff from 0.13.1 to 0.13.2 [\#234](https://github.com/geertmeersman/mobile_vikings/pull/234) ([dependabot[bot]](https://github.com/apps/dependabot))
- build\(deps\): bump ruff from 0.13.0 to 0.13.1 [\#233](https://github.com/geertmeersman/mobile_vikings/pull/233) ([dependabot[bot]](https://github.com/apps/dependabot))
- build\(deps\): bump actions/setup-python from 5 to 6 [\#232](https://github.com/geertmeersman/mobile_vikings/pull/232) ([dependabot[bot]](https://github.com/apps/dependabot))
- fix: semver calculation excluding dependabot [\#230](https://github.com/geertmeersman/mobile_vikings/pull/230) ([geertmeersman](https://github.com/geertmeersman))
- build\(deps\): bump ruff from 0.12.12 to 0.13.0 [\#229](https://github.com/geertmeersman/mobile_vikings/pull/229) ([dependabot[bot]](https://github.com/apps/dependabot))
- build\(deps\): bump ruff from 0.12.11 to 0.12.12 [\#228](https://github.com/geertmeersman/mobile_vikings/pull/228) ([dependabot[bot]](https://github.com/apps/dependabot))
- build\(deps\): bump actions/github-script from 7 to 8 [\#227](https://github.com/geertmeersman/mobile_vikings/pull/227) ([dependabot[bot]](https://github.com/apps/dependabot))
- build\(deps\): bump actions/stale from 9 to 10 [\#226](https://github.com/geertmeersman/mobile_vikings/pull/226) ([dependabot[bot]](https://github.com/apps/dependabot))
- build\(deps\): bump actions/setup-python from 5 to 6 [\#225](https://github.com/geertmeersman/mobile_vikings/pull/225) ([dependabot[bot]](https://github.com/apps/dependabot))
- build\(deps\): bump ruff from 0.12.10 to 0.12.11 [\#224](https://github.com/geertmeersman/mobile_vikings/pull/224) ([dependabot[bot]](https://github.com/apps/dependabot))
- build\(deps\): bump ruff from 0.12.9 to 0.12.10 [\#223](https://github.com/geertmeersman/mobile_vikings/pull/223) ([dependabot[bot]](https://github.com/apps/dependabot))
- build\(deps\): bump ruff from 0.12.8 to 0.12.9 [\#222](https://github.com/geertmeersman/mobile_vikings/pull/222) ([dependabot[bot]](https://github.com/apps/dependabot))
- build\(deps\): bump ruff from 0.12.7 to 0.12.8 [\#221](https://github.com/geertmeersman/mobile_vikings/pull/221) ([dependabot[bot]](https://github.com/apps/dependabot))
- build\(deps\): bump actions/checkout from 4 to 5 [\#220](https://github.com/geertmeersman/mobile_vikings/pull/220) ([dependabot[bot]](https://github.com/apps/dependabot))

## [v3.0.0](https://github.com/geertmeersman/mobile_vikings/tree/v3.0.0) (2025-08-06)

[Full Changelog](https://github.com/geertmeersman/mobile_vikings/compare/v2.1.1...v3.0.0)

**Merged pull requests:**

- chore: Pass config\_entry explicitly to DataUpdateCoordinator to avoid C… [\#219](https://github.com/geertmeersman/mobile_vikings/pull/219) ([geertmeersman](https://github.com/geertmeersman))
- build\(deps\): bump ruff from 0.12.4 to 0.12.7 [\#218](https://github.com/geertmeersman/mobile_vikings/pull/218) ([dependabot[bot]](https://github.com/apps/dependabot))
- build\(deps\): bump hugo19941994/delete-draft-releases from 1.0.1 to 2.0.0 [\#217](https://github.com/geertmeersman/mobile_vikings/pull/217) ([dependabot[bot]](https://github.com/apps/dependabot))
- build\(deps\): update pip requirement from \<25.2,\>=8.0.3 to \>=8.0.3,\<25.3 [\#216](https://github.com/geertmeersman/mobile_vikings/pull/216) ([dependabot[bot]](https://github.com/apps/dependabot))

## [v2.1.1](https://github.com/geertmeersman/mobile_vikings/tree/v2.1.1) (2025-07-25)

[Full Changelog](https://github.com/geertmeersman/mobile_vikings/compare/v2.1.0...v2.1.1)

**Merged pull requests:**

- chore: total bundle size in gigabytes is now available for each bundle period. [\#215](https://github.com/geertmeersman/mobile_vikings/pull/215) ([geertmeersman](https://github.com/geertmeersman))
- build\(deps\): bump ruff from 0.12.3 to 0.12.4 [\#214](https://github.com/geertmeersman/mobile_vikings/pull/214) ([dependabot[bot]](https://github.com/apps/dependabot))

## [v2.1.0](https://github.com/geertmeersman/mobile_vikings/tree/v2.1.0) (2025-07-19)

[Full Changelog](https://github.com/geertmeersman/mobile_vikings/compare/v2.0.2...v2.1.0)

**Merged pull requests:**

- feat: Additional details \("category", "valid\_from", "valid\_until"\) for periods [\#213](https://github.com/geertmeersman/mobile_vikings/pull/213) ([geertmeersman](https://github.com/geertmeersman))
- build\(deps\): bump ruff from 0.12.1 to 0.12.3 [\#212](https://github.com/geertmeersman/mobile_vikings/pull/212) ([dependabot[bot]](https://github.com/apps/dependabot))
- build\(deps\): bump ruff from 0.12.0 to 0.12.1 [\#211](https://github.com/geertmeersman/mobile_vikings/pull/211) ([dependabot[bot]](https://github.com/apps/dependabot))
- build\(deps\): bump ruff from 0.11.13 to 0.12.0 [\#210](https://github.com/geertmeersman/mobile_vikings/pull/210) ([dependabot[bot]](https://github.com/apps/dependabot))
- fix: reduce to 1 commit when releasing [\#209](https://github.com/geertmeersman/mobile_vikings/pull/209) ([geertmeersman](https://github.com/geertmeersman))
- fix: sync dev-current workflow trigger [\#208](https://github.com/geertmeersman/mobile_vikings/pull/208) ([geertmeersman](https://github.com/geertmeersman))
- build\(deps\): bump ruff from 0.11.12 to 0.11.13 [\#207](https://github.com/geertmeersman/mobile_vikings/pull/207) ([dependabot[bot]](https://github.com/apps/dependabot))
- build\(deps\): bump ruff from 0.11.5 to 0.11.12 [\#206](https://github.com/geertmeersman/mobile_vikings/pull/206) ([dependabot[bot]](https://github.com/apps/dependabot))
- build\(deps\): update pip requirement from \<25.1,\>=8.0.3 to \>=8.0.3,\<25.2 [\#201](https://github.com/geertmeersman/mobile_vikings/pull/201) ([dependabot[bot]](https://github.com/apps/dependabot))

## [v2.0.2](https://github.com/geertmeersman/mobile_vikings/tree/v2.0.2) (2025-04-17)

[Full Changelog](https://github.com/geertmeersman/mobile_vikings/compare/v2.0.1...v2.0.2)

**Merged pull requests:**

- docs: JIM Mobile additions [\#198](https://github.com/geertmeersman/mobile_vikings/pull/198) ([geertmeersman](https://github.com/geertmeersman))

## [v2.0.1](https://github.com/geertmeersman/mobile_vikings/tree/v2.0.1) (2025-04-17)

[Full Changelog](https://github.com/geertmeersman/mobile_vikings/compare/v2.0.0...v2.0.1)

**Merged pull requests:**

- fix: binary sensor data usage alert fixed after JIMMobile merge [\#197](https://github.com/geertmeersman/mobile_vikings/pull/197) ([geertmeersman](https://github.com/geertmeersman))

## [v2.0.0](https://github.com/geertmeersman/mobile_vikings/tree/v2.0.0) (2025-04-17)

[Full Changelog](https://github.com/geertmeersman/mobile_vikings/compare/v1.1.0...v2.0.0)

**Merged pull requests:**

- build\(deps\): bump ruff from 0.11.0 to 0.11.5 [\#196](https://github.com/geertmeersman/mobile_vikings/pull/196) ([dependabot[bot]](https://github.com/apps/dependabot))
- feat: JIM Mobile support [\#185](https://github.com/geertmeersman/mobile_vikings/pull/185) ([myTselection](https://github.com/myTselection))

## [v1.1.0](https://github.com/geertmeersman/mobile_vikings/tree/v1.1.0) (2025-03-24)

[Full Changelog](https://github.com/geertmeersman/mobile_vikings/compare/v1.0.6...v1.1.0)

**Closed issues:**

- Did it stop working ? [\#187](https://github.com/geertmeersman/mobile_vikings/issues/187)

**Merged pull requests:**

- fix: deprecation - new options flow properties [\#193](https://github.com/geertmeersman/mobile_vikings/pull/193) ([geertmeersman](https://github.com/geertmeersman))
- build\(deps\): bump ruff from 0.9.7 to 0.11.0 [\#192](https://github.com/geertmeersman/mobile_vikings/pull/192) ([dependabot[bot]](https://github.com/apps/dependabot))
- build\(deps\): bump ruff from 0.8.6 to 0.9.7 [\#189](https://github.com/geertmeersman/mobile_vikings/pull/189) ([dependabot[bot]](https://github.com/apps/dependabot))
- build\(deps\): update pip requirement from \<24.4,\>=8.0.3 to \>=8.0.3,\<25.1 [\#183](https://github.com/geertmeersman/mobile_vikings/pull/183) ([dependabot[bot]](https://github.com/apps/dependabot))
- chore: spellcheck [\#180](https://github.com/geertmeersman/mobile_vikings/pull/180) ([geertmeersman](https://github.com/geertmeersman))
- chore: Sync dev-current with main github workflow [\#179](https://github.com/geertmeersman/mobile_vikings/pull/179) ([geertmeersman](https://github.com/geertmeersman))
- fix: config\_flow improvements [\#178](https://github.com/geertmeersman/mobile_vikings/pull/178) ([geertmeersman](https://github.com/geertmeersman))
- chore: codespelling [\#177](https://github.com/geertmeersman/mobile_vikings/pull/177) ([geertmeersman](https://github.com/geertmeersman))

## [v1.0.6](https://github.com/geertmeersman/mobile_vikings/tree/v1.0.6) (2025-01-09)

[Full Changelog](https://github.com/geertmeersman/mobile_vikings/compare/v1.0.5...v1.0.6)

**Merged pull requests:**

- fix: catch 4xx errors when fetching balance and continue if it appears [\#176](https://github.com/geertmeersman/mobile_vikings/pull/176) ([geertmeersman](https://github.com/geertmeersman))
- fix: only get balance data when msisdn is known [\#175](https://github.com/geertmeersman/mobile_vikings/pull/175) ([geertmeersman](https://github.com/geertmeersman))
- build\(deps\): bump ruff from 0.8.4 to 0.8.6 [\#174](https://github.com/geertmeersman/mobile_vikings/pull/174) ([dependabot[bot]](https://github.com/apps/dependabot))
- chore: improved precommit [\#173](https://github.com/geertmeersman/mobile_vikings/pull/173) ([geertmeersman](https://github.com/geertmeersman))

## [v1.0.5](https://github.com/geertmeersman/mobile_vikings/tree/v1.0.5) (2024-12-27)

[Full Changelog](https://github.com/geertmeersman/mobile_vikings/compare/v1.0.4...v1.0.5)

**Merged pull requests:**

- fix: split subscriptions and add fixed internet, use latest MV API endpoint [\#172](https://github.com/geertmeersman/mobile_vikings/pull/172) ([geertmeersman](https://github.com/geertmeersman))
- fix: pretty-format-json [\#171](https://github.com/geertmeersman/mobile_vikings/pull/171) ([geertmeersman](https://github.com/geertmeersman))

## [v1.0.4](https://github.com/geertmeersman/mobile_vikings/tree/v1.0.4) (2024-12-26)

[Full Changelog](https://github.com/geertmeersman/mobile_vikings/compare/v1.0.2...v1.0.4)

**Merged pull requests:**

- fix: add modem sensor again after API update [\#170](https://github.com/geertmeersman/mobile_vikings/pull/170) ([geertmeersman](https://github.com/geertmeersman))

## [v1.0.2](https://github.com/geertmeersman/mobile_vikings/tree/v1.0.2) (2024-12-26)

[Full Changelog](https://github.com/geertmeersman/mobile_vikings/compare/v1.0.1...v1.0.2)

**Merged pull requests:**

- fix: Improved logic for updating validity dates of aggregated bundles to ensure accuracy [\#169](https://github.com/geertmeersman/mobile_vikings/pull/169) ([geertmeersman](https://github.com/geertmeersman))
- build\(deps\): bump ruff from 0.8.2 to 0.8.4 [\#168](https://github.com/geertmeersman/mobile_vikings/pull/168) ([dependabot[bot]](https://github.com/apps/dependabot))
- fix: Add debug when API is in error [\#166](https://github.com/geertmeersman/mobile_vikings/pull/166) ([geertmeersman](https://github.com/geertmeersman))

## [v1.0.1](https://github.com/geertmeersman/mobile_vikings/tree/v1.0.1) (2024-12-16)

[Full Changelog](https://github.com/geertmeersman/mobile_vikings/compare/v1.0.0...v1.0.1)

**Merged pull requests:**

- fix: Enhanced data integrity by filtering out erroneous entries during data processing [\#165](https://github.com/geertmeersman/mobile_vikings/pull/165) ([geertmeersman](https://github.com/geertmeersman))

## [v1.0.0](https://github.com/geertmeersman/mobile_vikings/tree/v1.0.0) (2024-12-14)

[Full Changelog](https://github.com/geertmeersman/mobile_vikings/compare/v0.7.0...v1.0.0)

**Closed issues:**

- Make modem settings optional  [\#151](https://github.com/geertmeersman/mobile_vikings/issues/151)

**Merged pull requests:**

- feat: MV Official API [\#164](https://github.com/geertmeersman/mobile_vikings/pull/164) ([geertmeersman](https://github.com/geertmeersman))
- build\(deps\): bump ruff from 0.8.1 to 0.8.2 [\#163](https://github.com/geertmeersman/mobile_vikings/pull/163) ([dependabot[bot]](https://github.com/apps/dependabot))
- build\(deps\): bump ruff from 0.8.0 to 0.8.1 [\#162](https://github.com/geertmeersman/mobile_vikings/pull/162) ([dependabot[bot]](https://github.com/apps/dependabot))
- fix: github workflow delete pre-releases on release [\#161](https://github.com/geertmeersman/mobile_vikings/pull/161) ([geertmeersman](https://github.com/geertmeersman))
- fix: beta release zip file [\#160](https://github.com/geertmeersman/mobile_vikings/pull/160) ([geertmeersman](https://github.com/geertmeersman))
- build\(deps\): bump ruff from 0.7.4 to 0.8.0 [\#159](https://github.com/geertmeersman/mobile_vikings/pull/159) ([dependabot[bot]](https://github.com/apps/dependabot))
- build\(deps\): bump ruff from 0.7.3 to 0.7.4 [\#158](https://github.com/geertmeersman/mobile_vikings/pull/158) ([dependabot[bot]](https://github.com/apps/dependabot))
- build\(deps\): bump ruff from 0.7.2 to 0.7.3 [\#157](https://github.com/geertmeersman/mobile_vikings/pull/157) ([dependabot[bot]](https://github.com/apps/dependabot))
- chore: zip\_release for hacs [\#156](https://github.com/geertmeersman/mobile_vikings/pull/156) ([geertmeersman](https://github.com/geertmeersman))

## [v0.7.0](https://github.com/geertmeersman/mobile_vikings/tree/v0.7.0) (2024-11-05)

[Full Changelog](https://github.com/geertmeersman/mobile_vikings/compare/v0.6.0...v0.7.0)

**Closed issues:**

- Suggestions from MV dev team [\#125](https://github.com/geertmeersman/mobile_vikings/issues/125)
- Support for mobilevikings.pl accounts [\#99](https://github.com/geertmeersman/mobile_vikings/issues/99)

**Merged pull requests:**

- fix: make modem settings optional [\#155](https://github.com/geertmeersman/mobile_vikings/pull/155) ([geertmeersman](https://github.com/geertmeersman))
- docs: release template [\#154](https://github.com/geertmeersman/mobile_vikings/pull/154) ([geertmeersman](https://github.com/geertmeersman))
- build\(deps\): bump ruff from 0.7.1 to 0.7.2 [\#153](https://github.com/geertmeersman/mobile_vikings/pull/153) ([dependabot[bot]](https://github.com/apps/dependabot))
- build\(deps\): bump colorlog from 6.8.2 to 6.9.0 [\#152](https://github.com/geertmeersman/mobile_vikings/pull/152) ([dependabot[bot]](https://github.com/apps/dependabot))
- build\(deps\): update pip requirement from \<24.3,\>=8.0.3 to \>=8.0.3,\<24.4 [\#150](https://github.com/geertmeersman/mobile_vikings/pull/150) ([dependabot[bot]](https://github.com/apps/dependabot))
- build\(deps\): bump ruff from 0.7.0 to 0.7.1 [\#149](https://github.com/geertmeersman/mobile_vikings/pull/149) ([dependabot[bot]](https://github.com/apps/dependabot))
- build\(deps\): bump ruff from 0.6.9 to 0.7.0 [\#148](https://github.com/geertmeersman/mobile_vikings/pull/148) ([dependabot[bot]](https://github.com/apps/dependabot))
- build\(deps\): bump ruff from 0.6.7 to 0.6.9 [\#147](https://github.com/geertmeersman/mobile_vikings/pull/147) ([dependabot[bot]](https://github.com/apps/dependabot))
- build\(deps\): bump ruff from 0.6.5 to 0.6.7 [\#145](https://github.com/geertmeersman/mobile_vikings/pull/145) ([dependabot[bot]](https://github.com/apps/dependabot))
- build\(deps\): bump ruff from 0.6.3 to 0.6.5 [\#144](https://github.com/geertmeersman/mobile_vikings/pull/144) ([dependabot[bot]](https://github.com/apps/dependabot))
- build\(deps\): bump ruff from 0.6.1 to 0.6.3 [\#142](https://github.com/geertmeersman/mobile_vikings/pull/142) ([dependabot[bot]](https://github.com/apps/dependabot))
- build\(deps\): bump ruff from 0.5.1 to 0.6.1 [\#140](https://github.com/geertmeersman/mobile_vikings/pull/140) ([dependabot[bot]](https://github.com/apps/dependabot))
- build\(deps\): update pip requirement from \<24.2,\>=8.0.3 to \>=8.0.3,\<24.3 [\#137](https://github.com/geertmeersman/mobile_vikings/pull/137) ([dependabot[bot]](https://github.com/apps/dependabot))
- build\(deps\): bump ruff from 0.5.0 to 0.5.1 [\#133](https://github.com/geertmeersman/mobile_vikings/pull/133) ([dependabot[bot]](https://github.com/apps/dependabot))
- build\(deps\): bump ruff from 0.4.9 to 0.5.0 [\#132](https://github.com/geertmeersman/mobile_vikings/pull/132) ([dependabot[bot]](https://github.com/apps/dependabot))
- build\(deps\): update pip requirement from \<24.1,\>=8.0.3 to \>=8.0.3,\<24.2 [\#131](https://github.com/geertmeersman/mobile_vikings/pull/131) ([dependabot[bot]](https://github.com/apps/dependabot))
- build\(deps\): bump ruff from 0.4.8 to 0.4.9 [\#129](https://github.com/geertmeersman/mobile_vikings/pull/129) ([dependabot[bot]](https://github.com/apps/dependabot))
- build\(deps\): bump ruff from 0.4.7 to 0.4.8 [\#128](https://github.com/geertmeersman/mobile_vikings/pull/128) ([dependabot[bot]](https://github.com/apps/dependabot))
- build\(deps\): bump ruff from 0.4.5 to 0.4.7 [\#127](https://github.com/geertmeersman/mobile_vikings/pull/127) ([dependabot[bot]](https://github.com/apps/dependabot))
- build\(deps\): bump ruff from 0.4.4 to 0.4.5 [\#126](https://github.com/geertmeersman/mobile_vikings/pull/126) ([dependabot[bot]](https://github.com/apps/dependabot))
- build\(deps\): bump ruff from 0.4.3 to 0.4.4 [\#124](https://github.com/geertmeersman/mobile_vikings/pull/124) ([dependabot[bot]](https://github.com/apps/dependabot))
- build\(deps\): bump ruff from 0.4.2 to 0.4.3 [\#123](https://github.com/geertmeersman/mobile_vikings/pull/123) ([dependabot[bot]](https://github.com/apps/dependabot))
- build\(deps\): bump ruff from 0.4.1 to 0.4.2 [\#122](https://github.com/geertmeersman/mobile_vikings/pull/122) ([dependabot[bot]](https://github.com/apps/dependabot))
- build\(deps\): bump ruff from 0.3.7 to 0.4.1 [\#121](https://github.com/geertmeersman/mobile_vikings/pull/121) ([dependabot[bot]](https://github.com/apps/dependabot))
- build\(deps\): bump ruff from 0.3.5 to 0.3.7 [\#120](https://github.com/geertmeersman/mobile_vikings/pull/120) ([dependabot[bot]](https://github.com/apps/dependabot))
- build\(deps\): bump ruff from 0.3.4 to 0.3.5 [\#119](https://github.com/geertmeersman/mobile_vikings/pull/119) ([dependabot[bot]](https://github.com/apps/dependabot))
- build\(deps\): bump ruff from 0.3.3 to 0.3.4 [\#118](https://github.com/geertmeersman/mobile_vikings/pull/118) ([dependabot[bot]](https://github.com/apps/dependabot))
- refactor: improve github workflows [\#117](https://github.com/geertmeersman/mobile_vikings/pull/117) ([geertmeersman](https://github.com/geertmeersman))
- build\(deps\): bump ruff from 0.3.2 to 0.3.3 [\#116](https://github.com/geertmeersman/mobile_vikings/pull/116) ([dependabot[bot]](https://github.com/apps/dependabot))
- docs: bug\_report markdown [\#115](https://github.com/geertmeersman/mobile_vikings/pull/115) ([geertmeersman](https://github.com/geertmeersman))
- build\(deps\): bump ruff from 0.3.0 to 0.3.2 [\#114](https://github.com/geertmeersman/mobile_vikings/pull/114) ([dependabot[bot]](https://github.com/apps/dependabot))
- build\(deps\): bump ruff from 0.2.2 to 0.3.0 [\#113](https://github.com/geertmeersman/mobile_vikings/pull/113) ([dependabot[bot]](https://github.com/apps/dependabot))
- build\(deps\): bump ruff from 0.2.1 to 0.2.2 [\#112](https://github.com/geertmeersman/mobile_vikings/pull/112) ([dependabot[bot]](https://github.com/apps/dependabot))

## [v0.6.0](https://github.com/geertmeersman/mobile_vikings/tree/v0.6.0) (2024-02-14)

[Full Changelog](https://github.com/geertmeersman/mobile_vikings/compare/v0.5.3...v0.6.0)

**Closed issues:**

- Add "Home internet" [\#100](https://github.com/geertmeersman/mobile_vikings/issues/100)

**Merged pull requests:**

- feat: fixed internet sensors [\#111](https://github.com/geertmeersman/mobile_vikings/pull/111) ([geertmeersman](https://github.com/geertmeersman))
- build\(deps\): bump ruff from 0.2.0 to 0.2.1 [\#110](https://github.com/geertmeersman/mobile_vikings/pull/110) ([dependabot[bot]](https://github.com/apps/dependabot))
- refactor: lint [\#109](https://github.com/geertmeersman/mobile_vikings/pull/109) ([geertmeersman](https://github.com/geertmeersman))
- build\(deps\): bump release-drafter/release-drafter from 5 to 6 [\#108](https://github.com/geertmeersman/mobile_vikings/pull/108) ([dependabot[bot]](https://github.com/apps/dependabot))
- build\(deps\): bump ruff from 0.1.14 to 0.2.0 [\#107](https://github.com/geertmeersman/mobile_vikings/pull/107) ([dependabot[bot]](https://github.com/apps/dependabot))
- build\(deps\): update pip requirement from \<23.4,\>=8.0.3 to \>=8.0.3,\<24.1 [\#106](https://github.com/geertmeersman/mobile_vikings/pull/106) ([dependabot[bot]](https://github.com/apps/dependabot))
- build\(deps\): bump colorlog from 6.8.0 to 6.8.2 [\#105](https://github.com/geertmeersman/mobile_vikings/pull/105) ([dependabot[bot]](https://github.com/apps/dependabot))
- build\(deps\): bump actions/dependency-review-action from 3 to 4 [\#104](https://github.com/geertmeersman/mobile_vikings/pull/104) ([dependabot[bot]](https://github.com/apps/dependabot))
- build\(deps\): bump ruff from 0.1.13 to 0.1.14 [\#103](https://github.com/geertmeersman/mobile_vikings/pull/103) ([dependabot[bot]](https://github.com/apps/dependabot))
- build\(deps\): bump ruff from 0.1.11 to 0.1.13 [\#102](https://github.com/geertmeersman/mobile_vikings/pull/102) ([dependabot[bot]](https://github.com/apps/dependabot))
- build\(deps\): bump ruff from 0.1.9 to 0.1.11 [\#101](https://github.com/geertmeersman/mobile_vikings/pull/101) ([dependabot[bot]](https://github.com/apps/dependabot))
- build\(deps\): bump ruff from 0.1.8 to 0.1.9 [\#98](https://github.com/geertmeersman/mobile_vikings/pull/98) ([dependabot[bot]](https://github.com/apps/dependabot))

## [v0.5.3](https://github.com/geertmeersman/mobile_vikings/tree/v0.5.3) (2023-12-21)

[Full Changelog](https://github.com/geertmeersman/mobile_vikings/compare/v0.5.2...v0.5.3)

**Merged pull requests:**

- fix: jsonpath dependency [\#97](https://github.com/geertmeersman/mobile_vikings/pull/97) ([geertmeersman](https://github.com/geertmeersman))
- fix: remove requirements [\#96](https://github.com/geertmeersman/mobile_vikings/pull/96) ([geertmeersman](https://github.com/geertmeersman))
- build\(deps\): bump ruff from 0.1.7 to 0.1.8 [\#95](https://github.com/geertmeersman/mobile_vikings/pull/95) ([dependabot[bot]](https://github.com/apps/dependabot))
- build\(deps\): bump github/codeql-action from 2 to 3 [\#94](https://github.com/geertmeersman/mobile_vikings/pull/94) ([dependabot[bot]](https://github.com/apps/dependabot))
- build\(deps\): bump actions/upload-artifact from 3 to 4 [\#93](https://github.com/geertmeersman/mobile_vikings/pull/93) ([dependabot[bot]](https://github.com/apps/dependabot))
- build\(deps\): bump actions/setup-python from 4.7.1 to 5.0.0 [\#92](https://github.com/geertmeersman/mobile_vikings/pull/92) ([dependabot[bot]](https://github.com/apps/dependabot))
- build\(deps\): bump heinrichreimer/github-changelog-generator-action from 2.3 to 2.4 [\#91](https://github.com/geertmeersman/mobile_vikings/pull/91) ([dependabot[bot]](https://github.com/apps/dependabot))
- build\(deps\): bump actions/stale from 8 to 9 [\#90](https://github.com/geertmeersman/mobile_vikings/pull/90) ([dependabot[bot]](https://github.com/apps/dependabot))
- build\(deps\): bump ruff from 0.1.6 to 0.1.7 [\#89](https://github.com/geertmeersman/mobile_vikings/pull/89) ([dependabot[bot]](https://github.com/apps/dependabot))
- build\(deps\): bump colorlog from 6.7.0 to 6.8.0 [\#88](https://github.com/geertmeersman/mobile_vikings/pull/88) ([dependabot[bot]](https://github.com/apps/dependabot))

## [v0.5.2](https://github.com/geertmeersman/mobile_vikings/tree/v0.5.2) (2023-11-28)

[Full Changelog](https://github.com/geertmeersman/mobile_vikings/compare/v0.5.1...v0.5.2)

**Merged pull requests:**

- fix: filter out sensitive fields in debug [\#87](https://github.com/geertmeersman/mobile_vikings/pull/87) ([geertmeersman](https://github.com/geertmeersman))

## [v0.5.1](https://github.com/geertmeersman/mobile_vikings/tree/v0.5.1) (2023-11-28)

[Full Changelog](https://github.com/geertmeersman/mobile_vikings/compare/v0.5.0...v0.5.1)

**Merged pull requests:**

- fix: filter out password when debugging [\#86](https://github.com/geertmeersman/mobile_vikings/pull/86) ([geertmeersman](https://github.com/geertmeersman))
- build\(deps\): bump actions/upload-artifact from 2 to 3 [\#85](https://github.com/geertmeersman/mobile_vikings/pull/85) ([dependabot[bot]](https://github.com/apps/dependabot))

## [v0.5.0](https://github.com/geertmeersman/mobile_vikings/tree/v0.5.0) (2023-11-25)

[Full Changelog](https://github.com/geertmeersman/mobile_vikings/compare/v0.4.2...v0.5.0)

**Closed issues:**

- Internet Sensors [\#65](https://github.com/geertmeersman/mobile_vikings/issues/65)

**Merged pull requests:**

- fix: config flow fix [\#84](https://github.com/geertmeersman/mobile_vikings/pull/84) ([geertmeersman](https://github.com/geertmeersman))
- build\(deps\): bump ruff from 0.1.5 to 0.1.6 [\#83](https://github.com/geertmeersman/mobile_vikings/pull/83) ([dependabot[bot]](https://github.com/apps/dependabot))
- build\(deps\): bump actions/github-script from 6 to 7 [\#82](https://github.com/geertmeersman/mobile_vikings/pull/82) ([dependabot[bot]](https://github.com/apps/dependabot))
- build\(deps\): bump actions/upload-artifact from 2 to 3 [\#81](https://github.com/geertmeersman/mobile_vikings/pull/81) ([dependabot[bot]](https://github.com/apps/dependabot))
- build\(deps\): bump ruff from 0.1.4 to 0.1.5 [\#80](https://github.com/geertmeersman/mobile_vikings/pull/80) ([dependabot[bot]](https://github.com/apps/dependabot))
- fix: Release workflow - remove path from zip [\#79](https://github.com/geertmeersman/mobile_vikings/pull/79) ([geertmeersman](https://github.com/geertmeersman))
- fix: Release workflow - add zip artifact [\#78](https://github.com/geertmeersman/mobile_vikings/pull/78) ([geertmeersman](https://github.com/geertmeersman))
- build\(deps\): bump ruff from 0.1.3 to 0.1.4 [\#77](https://github.com/geertmeersman/mobile_vikings/pull/77) ([dependabot[bot]](https://github.com/apps/dependabot))
- fix: Bump Python and HA [\#76](https://github.com/geertmeersman/mobile_vikings/pull/76) ([geertmeersman](https://github.com/geertmeersman))
- build\(deps\): bump ruff from 0.0.292 to 0.1.3 [\#75](https://github.com/geertmeersman/mobile_vikings/pull/75) ([dependabot[bot]](https://github.com/apps/dependabot))
- build\(deps\): update pip requirement from \<23.3,\>=8.0.3 to \>=8.0.3,\<23.4 [\#73](https://github.com/geertmeersman/mobile_vikings/pull/73) ([dependabot[bot]](https://github.com/apps/dependabot))

## [v0.4.2](https://github.com/geertmeersman/mobile_vikings/tree/v0.4.2) (2023-10-05)

[Full Changelog](https://github.com/geertmeersman/mobile_vikings/compare/v0.4.1...v0.4.2)

**Merged pull requests:**

- fix: sensor increment for bundle [\#72](https://github.com/geertmeersman/mobile_vikings/pull/72) ([geertmeersman](https://github.com/geertmeersman))

## [v0.4.1](https://github.com/geertmeersman/mobile_vikings/tree/v0.4.1) (2023-10-05)

[Full Changelog](https://github.com/geertmeersman/mobile_vikings/compare/v0.4.0...v0.4.1)

**Closed issues:**

- Remaining credit when monthly "bundle" has expired [\#66](https://github.com/geertmeersman/mobile_vikings/issues/66)

**Merged pull requests:**

- fix: add all different bundle sensors [\#71](https://github.com/geertmeersman/mobile_vikings/pull/71) ([geertmeersman](https://github.com/geertmeersman))

## [v0.4.0](https://github.com/geertmeersman/mobile_vikings/tree/v0.4.0) (2023-10-05)

[Full Changelog](https://github.com/geertmeersman/mobile_vikings/compare/v0.3.2...v0.4.0)

**Merged pull requests:**

- feat: add credit as an individual sensor, references \#66 [\#70](https://github.com/geertmeersman/mobile_vikings/pull/70) ([geertmeersman](https://github.com/geertmeersman))
- refactor: logging [\#69](https://github.com/geertmeersman/mobile_vikings/pull/69) ([geertmeersman](https://github.com/geertmeersman))
- Bump ruff from 0.0.291 to 0.0.292 [\#68](https://github.com/geertmeersman/mobile_vikings/pull/68) ([dependabot[bot]](https://github.com/apps/dependabot))
- Bump actions/setup-python from 4.7.0 to 4.7.1 [\#67](https://github.com/geertmeersman/mobile_vikings/pull/67) ([dependabot[bot]](https://github.com/apps/dependabot))
- Bump ruff from 0.0.290 to 0.0.291 [\#64](https://github.com/geertmeersman/mobile_vikings/pull/64) ([dependabot[bot]](https://github.com/apps/dependabot))

## [v0.3.2](https://github.com/geertmeersman/mobile_vikings/tree/v0.3.2) (2023-09-22)

[Full Changelog](https://github.com/geertmeersman/mobile_vikings/compare/v0.3.1...v0.3.2)

**Closed issues:**

- Service unavailable [\#62](https://github.com/geertmeersman/mobile_vikings/issues/62)

**Merged pull requests:**

- fix: Bad credentials exception added, references \#62 [\#63](https://github.com/geertmeersman/mobile_vikings/pull/63) ([geertmeersman](https://github.com/geertmeersman))
- Bump ruff from 0.0.288 to 0.0.290 [\#61](https://github.com/geertmeersman/mobile_vikings/pull/61) ([dependabot[bot]](https://github.com/apps/dependabot))
- Bump ruff from 0.0.287 to 0.0.288 [\#60](https://github.com/geertmeersman/mobile_vikings/pull/60) ([dependabot[bot]](https://github.com/apps/dependabot))
- Bump ruff from 0.0.286 to 0.0.287 [\#59](https://github.com/geertmeersman/mobile_vikings/pull/59) ([dependabot[bot]](https://github.com/apps/dependabot))
- Bump actions/checkout from 3 to 4 [\#58](https://github.com/geertmeersman/mobile_vikings/pull/58) ([dependabot[bot]](https://github.com/apps/dependabot))
- Bump ruff from 0.0.285 to 0.0.286 [\#57](https://github.com/geertmeersman/mobile_vikings/pull/57) ([dependabot[bot]](https://github.com/apps/dependabot))
- fix: f-string for STARTUP [\#56](https://github.com/geertmeersman/mobile_vikings/pull/56) ([geertmeersman](https://github.com/geertmeersman))
- Bump ruff from 0.0.278 to 0.0.285 [\#55](https://github.com/geertmeersman/mobile_vikings/pull/55) ([dependabot[bot]](https://github.com/apps/dependabot))
- Bump actions/setup-python from 4.6.1 to 4.7.0 [\#50](https://github.com/geertmeersman/mobile_vikings/pull/50) ([dependabot[bot]](https://github.com/apps/dependabot))
- Bump ruff from 0.0.277 to 0.0.278 [\#49](https://github.com/geertmeersman/mobile_vikings/pull/49) ([dependabot[bot]](https://github.com/apps/dependabot))
- Update pip requirement from \<23.2,\>=8.0.3 to \>=8.0.3,\<23.3 [\#48](https://github.com/geertmeersman/mobile_vikings/pull/48) ([dependabot[bot]](https://github.com/apps/dependabot))
- Bump ruff from 0.0.275 to 0.0.277 [\#47](https://github.com/geertmeersman/mobile_vikings/pull/47) ([dependabot[bot]](https://github.com/apps/dependabot))
- docs: troubleshooting [\#45](https://github.com/geertmeersman/mobile_vikings/pull/45) ([geertmeersman](https://github.com/geertmeersman))
- docs: repo finally added to HACS [\#44](https://github.com/geertmeersman/mobile_vikings/pull/44) ([geertmeersman](https://github.com/geertmeersman))
- Bump ruff from 0.0.272 to 0.0.275 [\#43](https://github.com/geertmeersman/mobile_vikings/pull/43) ([dependabot[bot]](https://github.com/apps/dependabot))
- Create FUNDING.yml [\#42](https://github.com/geertmeersman/mobile_vikings/pull/42) ([geertmeersman](https://github.com/geertmeersman))
- Bump ruff from 0.0.270 to 0.0.272 [\#41](https://github.com/geertmeersman/mobile_vikings/pull/41) ([dependabot[bot]](https://github.com/apps/dependabot))
- fix: beta release [\#40](https://github.com/geertmeersman/mobile_vikings/pull/40) ([geertmeersman](https://github.com/geertmeersman))

## [v0.3.1](https://github.com/geertmeersman/mobile_vikings/tree/v0.3.1) (2023-06-01)

[Full Changelog](https://github.com/geertmeersman/mobile_vikings/compare/v0.3.0...v0.3.1)

**Merged pull requests:**

- fix: Improved period percentage [\#39](https://github.com/geertmeersman/mobile_vikings/pull/39) ([geertmeersman](https://github.com/geertmeersman))
- refactor: pre-commit & workflows [\#38](https://github.com/geertmeersman/mobile_vikings/pull/38) ([geertmeersman](https://github.com/geertmeersman))
- Bump ruff from 0.0.267 to 0.0.270 [\#37](https://github.com/geertmeersman/mobile_vikings/pull/37) ([dependabot[bot]](https://github.com/apps/dependabot))
- Bump actions/setup-python from 4.6.0 to 4.6.1 [\#36](https://github.com/geertmeersman/mobile_vikings/pull/36) ([dependabot[bot]](https://github.com/apps/dependabot))
- Discord webhook [\#33](https://github.com/geertmeersman/mobile_vikings/pull/33) ([geertmeersman](https://github.com/geertmeersman))
- Bump danielchabr/pr-labels-checker from 3.1 to 3.2 [\#32](https://github.com/geertmeersman/mobile_vikings/pull/32) ([dependabot[bot]](https://github.com/apps/dependabot))
- Bump ruff from 0.0.265 to 0.0.267 [\#31](https://github.com/geertmeersman/mobile_vikings/pull/31) ([dependabot[bot]](https://github.com/apps/dependabot))

## [v0.3.0](https://github.com/geertmeersman/mobile_vikings/tree/v0.3.0) (2023-05-09)

[Full Changelog](https://github.com/geertmeersman/mobile_vikings/compare/v0.2.3...v0.3.0)

**Merged pull requests:**

- Invoice sensors [\#30](https://github.com/geertmeersman/mobile_vikings/pull/30) ([geertmeersman](https://github.com/geertmeersman))
- Bump ruff from 0.0.263 to 0.0.265 [\#29](https://github.com/geertmeersman/mobile_vikings/pull/29) ([dependabot[bot]](https://github.com/apps/dependabot))
- Bump ruff from 0.0.262 to 0.0.263 [\#28](https://github.com/geertmeersman/mobile_vikings/pull/28) ([dependabot[bot]](https://github.com/apps/dependabot))
- Bump actions/setup-python from 4.5.0 to 4.6.0 [\#27](https://github.com/geertmeersman/mobile_vikings/pull/27) ([dependabot[bot]](https://github.com/apps/dependabot))
- Bump ruff from 0.0.261 to 0.0.262 [\#26](https://github.com/geertmeersman/mobile_vikings/pull/26) ([dependabot[bot]](https://github.com/apps/dependabot))
- Manually launch version & release workflow [\#25](https://github.com/geertmeersman/mobile_vikings/pull/25) ([geertmeersman](https://github.com/geertmeersman))

## [v0.2.3](https://github.com/geertmeersman/mobile_vikings/tree/v0.2.3) (2023-04-24)

[Full Changelog](https://github.com/geertmeersman/mobile_vikings/compare/v0.2.2...v0.2.3)

**Merged pull requests:**

- Start & end date of the invoice period added [\#24](https://github.com/geertmeersman/mobile_vikings/pull/24) ([geertmeersman](https://github.com/geertmeersman))

## [v0.2.2](https://github.com/geertmeersman/mobile_vikings/tree/v0.2.2) (2023-04-24)

[Full Changelog](https://github.com/geertmeersman/mobile_vikings/compare/v0.2.1...v0.2.2)

**Merged pull requests:**

- Remaining days sensor added [\#23](https://github.com/geertmeersman/mobile_vikings/pull/23) ([geertmeersman](https://github.com/geertmeersman))

## [v0.2.1](https://github.com/geertmeersman/mobile_vikings/tree/v0.2.1) (2023-04-24)

[Full Changelog](https://github.com/geertmeersman/mobile_vikings/compare/v0.2.0...v0.2.1)

**Merged pull requests:**

- Icon improvements for blocked & pending Viking deals [\#22](https://github.com/geertmeersman/mobile_vikings/pull/22) ([geertmeersman](https://github.com/geertmeersman))

## [v0.2.0](https://github.com/geertmeersman/mobile_vikings/tree/v0.2.0) (2023-04-23)

[Full Changelog](https://github.com/geertmeersman/mobile_vikings/compare/v0.1.15...v0.2.0)

**Closed issues:**

- Retrying setup: Exception list index out of range [\#16](https://github.com/geertmeersman/mobile_vikings/issues/16)

**Merged pull requests:**

- Sensors added for blocked & pending Viking deals [\#21](https://github.com/geertmeersman/mobile_vikings/pull/21) ([geertmeersman](https://github.com/geertmeersman))

## [v0.1.15](https://github.com/geertmeersman/mobile_vikings/tree/v0.1.15) (2023-04-23)

[Full Changelog](https://github.com/geertmeersman/mobile_vikings/compare/v0.1.14...v0.1.15)

**Merged pull requests:**

- Condition on invoice address, references \#16 [\#20](https://github.com/geertmeersman/mobile_vikings/pull/20) ([geertmeersman](https://github.com/geertmeersman))

## [v0.1.14](https://github.com/geertmeersman/mobile_vikings/tree/v0.1.14) (2023-04-23)

[Full Changelog](https://github.com/geertmeersman/mobile_vikings/compare/v0.1.13...v0.1.14)

**Merged pull requests:**

- Condition on invoice address, references \#16 [\#19](https://github.com/geertmeersman/mobile_vikings/pull/19) ([geertmeersman](https://github.com/geertmeersman))

## [v0.1.13](https://github.com/geertmeersman/mobile_vikings/tree/v0.1.13) (2023-04-23)

[Full Changelog](https://github.com/geertmeersman/mobile_vikings/compare/v0.1.12...v0.1.13)

**Documentation:**

- Update bug\_report.md [\#15](https://github.com/geertmeersman/mobile_vikings/pull/15) ([geertmeersman](https://github.com/geertmeersman))

**Merged pull requests:**

- Cleanup extra data line [\#18](https://github.com/geertmeersman/mobile_vikings/pull/18) ([geertmeersman](https://github.com/geertmeersman))
- Extra debug added on api calls, refers \#16 [\#17](https://github.com/geertmeersman/mobile_vikings/pull/17) ([geertmeersman](https://github.com/geertmeersman))

## [v0.1.12](https://github.com/geertmeersman/mobile_vikings/tree/v0.1.12) (2023-04-21)

[Full Changelog](https://github.com/geertmeersman/mobile_vikings/compare/v0.1.11...v0.1.12)

**Documentation:**

- Update README.md [\#14](https://github.com/geertmeersman/mobile_vikings/pull/14) ([geertmeersman](https://github.com/geertmeersman))

## [v0.1.11](https://github.com/geertmeersman/mobile_vikings/tree/v0.1.11) (2023-04-18)

[Full Changelog](https://github.com/geertmeersman/mobile_vikings/compare/v0.1.10...v0.1.11)

**Merged pull requests:**

- Update pip requirement from \<23.1,\>=8.0.3 to \>=8.0.3,\<23.2 [\#13](https://github.com/geertmeersman/mobile_vikings/pull/13) ([dependabot[bot]](https://github.com/apps/dependabot))

## [v0.1.10](https://github.com/geertmeersman/mobile_vikings/tree/v0.1.10) (2023-04-12)

[Full Changelog](https://github.com/geertmeersman/mobile_vikings/compare/v0.1.9...v0.1.10)

**Merged pull requests:**

- labels & precommit [\#12](https://github.com/geertmeersman/mobile_vikings/pull/12) ([geertmeersman](https://github.com/geertmeersman))

## [v0.1.9](https://github.com/geertmeersman/mobile_vikings/tree/v0.1.9) (2023-04-10)

[Full Changelog](https://github.com/geertmeersman/mobile_vikings/compare/v0.1.8...v0.1.9)

**Documentation:**

- Update README.md [\#11](https://github.com/geertmeersman/mobile_vikings/pull/11) ([geertmeersman](https://github.com/geertmeersman))

## [v0.1.8](https://github.com/geertmeersman/mobile_vikings/tree/v0.1.8) (2023-04-10)

[Full Changelog](https://github.com/geertmeersman/mobile_vikings/compare/v0.1.7...v0.1.8)

**Documentation:**

- Brand images [\#10](https://github.com/geertmeersman/mobile_vikings/pull/10) ([geertmeersman](https://github.com/geertmeersman))

## [v0.1.7](https://github.com/geertmeersman/mobile_vikings/tree/v0.1.7) (2023-04-10)

[Full Changelog](https://github.com/geertmeersman/mobile_vikings/compare/v0.1.6...v0.1.7)

**Documentation:**

- new brand images [\#9](https://github.com/geertmeersman/mobile_vikings/pull/9) ([geertmeersman](https://github.com/geertmeersman))

## [v0.1.6](https://github.com/geertmeersman/mobile_vikings/tree/v0.1.6) (2023-04-10)

[Full Changelog](https://github.com/geertmeersman/mobile_vikings/compare/v0.1.5...v0.1.6)

**Documentation:**

- Update README.md [\#8](https://github.com/geertmeersman/mobile_vikings/pull/8) ([geertmeersman](https://github.com/geertmeersman))

**Merged pull requests:**

- Device name includes Nexxtmove [\#6](https://github.com/geertmeersman/mobile_vikings/pull/6) ([geertmeersman](https://github.com/geertmeersman))

## [v0.1.5](https://github.com/geertmeersman/mobile_vikings/tree/v0.1.5) (2023-04-10)

[Full Changelog](https://github.com/geertmeersman/mobile_vikings/compare/v0.1.4...v0.1.5)

**Documentation:**

- Update README.md [\#7](https://github.com/geertmeersman/mobile_vikings/pull/7) ([geertmeersman](https://github.com/geertmeersman))

## [v0.1.4](https://github.com/geertmeersman/mobile_vikings/tree/v0.1.4) (2023-04-10)

[Full Changelog](https://github.com/geertmeersman/mobile_vikings/compare/v0.1.3...v0.1.4)

**Merged pull requests:**

- CODEOWNERS file added [\#5](https://github.com/geertmeersman/mobile_vikings/pull/5) ([geertmeersman](https://github.com/geertmeersman))

## [v0.1.3](https://github.com/geertmeersman/mobile_vikings/tree/v0.1.3) (2023-04-09)

[Full Changelog](https://github.com/geertmeersman/mobile_vikings/compare/v0.1.2...v0.1.3)

**Documentation:**

- Icons replaced [\#3](https://github.com/geertmeersman/mobile_vikings/pull/3) ([geertmeersman](https://github.com/geertmeersman))

## [v0.1.2](https://github.com/geertmeersman/mobile_vikings/tree/v0.1.2) (2023-04-09)

[Full Changelog](https://github.com/geertmeersman/mobile_vikings/compare/v0.1.1...v0.1.2)

**Merged pull requests:**

- Bump ruff from 0.0.260 to 0.0.261 [\#1](https://github.com/geertmeersman/mobile_vikings/pull/1) ([dependabot[bot]](https://github.com/apps/dependabot))

## [v0.1.1](https://github.com/geertmeersman/mobile_vikings/tree/v0.1.1) (2023-04-09)

[Full Changelog](https://github.com/geertmeersman/mobile_vikings/compare/v0.1.0...v0.1.1)

**Documentation:**

- Update README.md [\#2](https://github.com/geertmeersman/mobile_vikings/pull/2) ([geertmeersman](https://github.com/geertmeersman))

## [v0.1.0](https://github.com/geertmeersman/mobile_vikings/tree/v0.1.0) (2023-04-09)

[Full Changelog](https://github.com/geertmeersman/mobile_vikings/compare/7620e25f0c5bf02101f34ad8b99bbfb2bb6f6ecf...v0.1.0)



\* *This Changelog was automatically generated by [github_changelog_generator](https://github.com/github-changelog-generator/github-changelog-generator)*
