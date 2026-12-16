# ESPHome Air contributor instructions

These instructions apply throughout the repository.

## Start with the plan

Read the [project overview](docs/planning/README.md) and the relevant sections before making changes.

- [Hardware](docs/planning/hardware.md) defines the models, enclosures and prototype choices.
- [Software](docs/planning/software.md) describes the configuration, layout and localization strategy.
- [Roadmap](docs/planning/roadmap.md) tracks milestones and verification steps.

Treat prototype choices and battery life targets as provisional. Update the relevant plan when a decision changes. Mark a roadmap item complete only when its acceptance criteria have been verified.

## Git workflow

1. Check the current branch and working tree with `git status --short --branch`. Preserve existing user changes.
2. Never commit directly to `main`. Create a branch from the intended base before editing, or reuse the current task branch if it already exists. Split independent tasks into separate branches.
3. Name branches `type/short-kebab-case-name`. Use lowercase English words and a descriptive type such as `feature`, `fix`, `refactor`, `docs`, `test`, `ci` or `chore`.
4. Keep commits focused and independently reviewable. Stage only intended changes. Review `git diff --cached` and run `git diff --cached --check` before committing.
5. Write English Conventional Commit subjects in the form `type(scope): imperative summary`. Use a short, meaningful scope, lowercase summary and no trailing period. Use `feat` for features.
6. Keep work local unless explicitly asked to push, open a pull request or merge. Leave version numbers, release tags and published artifacts unchanged unless requested. Never rewrite shared history or discard unrelated work without explicit approval.

| Branch | Example commit |
| --- | --- |
| `feature/battery-mode` | `feat(mini): add deep sleep between readings` |
| `refactor/shared-sensors` | `refactor(packages): extract shared climate sensors` |
| `fix/display-startup` | `fix(display): hide unavailable readings during startup` |
| `docs/wiring-guide` | `docs(hardware): document the I2C pin assignments` |

## Engineering standards

- Write code, comments, documentation and default labels in English. Keep translations in ESPHome YAML and Home Assistant resources.
- Follow existing formatting and naming conventions. Use descriptive identifiers, explicit units and named constants for meaningful thresholds. Keep functions and packages focused on one responsibility.
- Comment complex logic where it lives. Explain the reason for timing constraints, hardware workarounds, fallback behavior and non-obvious assumptions. Keep comments current and avoid restating obvious operations.
- Prefer built-in ESPHome components and reusable YAML packages. Keep custom C++ and Doxygen outside the initial scope. Introduce dependencies only when they solve a concrete requirement.
- Preserve one user-facing configuration for both models. Define device identity under `esphome.name` and `esphome.friendly_name` without duplicate substitutions. Keep battery mode an Air Mini option.
- Keep internal IDs independent of translated labels. Preserve existing Home Assistant entity identifiers where possible. Document breaking changes and migration steps.
- Handle missing readings and connection failures explicitly. Bound retries on battery power. Ensure disabled modules leave no dangling references or polling attempts.
- Keep credentials, API keys and private device data out of source control, examples and logs. Use ESPHome secrets and placeholders.
- Edit templates and translation sources first. Regenerate derived files with the project tools and review the resulting diff.

## Verification and handoff

- Run checks appropriate to the change. For documentation, verify links and examples. For logic changes, add or update tests, including a regression case for bug fixes where practical.
- For ESPHome changes, validate affected configurations with `esphome config` and compile affected builds with `esphome compile`. For shared changes, cover Mini, Mini with battery and Pro. Exercise optional modules both enabled and disabled where relevant.
- For localization or dashboard changes, check English and German output and confirm that entity references resolve.
- Distinguish configuration validation, compilation and physical device tests. Report which checks passed, failed or could not run and why. Never claim hardware behavior from a successful build alone.
- Review the final diff and working tree. Summarize the changes, verification results and any remaining risks or assumptions.
