# Project Scope — Shelley SD60 School Lunches

## Purpose

Maintain a reliable Home Assistant custom integration that presents public breakfast and lunch menu information from LINQ Connect for Shelley School District 60. The project should make school meal information convenient to use in Home Assistant dashboards, sensors, and calendars without requiring a LINQ account or student credentials.

## Supported district coverage

The current integration contains six configured schools:
- Dean Goodsell Elementary
- Hobbs Middle School
- Riverview Elementary
- Shelley High School
- Stuart Elementary
- Sunrise Elementary

School/building identifiers and the district identifier are maintained in `custom_components/linq_shelley/const.py`. Treat these as public menu identifiers, not authentication credentials.

## Current product capabilities

The documented feature set includes:
- Breakfast or lunch selection during setup.
- Today and tomorrow menu sensors for each configured school.
- Menu and 14-day menu sensors.
- Calendar entities.
- Full menu data in entity attributes.
- Shelley High School lunch group sensors: Main Menu, Hot n Ready, Grab N Go, and Shared Items.
- Hobbs Middle School lunch group sensors: Main Menu, Second Line, and Shared Items.
- Configurable polling interval and automatic coordinator refresh.
- Separate Home Assistant devices for each school.
- A Lovelace dashboard card/example and HACS distribution.

The README and implementation are the source of truth for exact entity details.

## Design principles

1. **Reliability first:** malformed, blocked, unavailable, or changed LINQ responses must fail visibly and safely.
2. **Compatibility:** preserve the integration domain `linq_shelley`, existing config entries, and entity IDs unless a migration is explicitly justified.
3. **Evidence-led parsing:** base parser behavior on observed LINQ responses and regression fixtures, not assumptions about undocumented fields.
4. **Useful Home Assistant entities:** expose predictable, concise states and structured attributes while respecting Home Assistant state and entity conventions.
5. **Privacy and data minimization:** the integration should not require student identity, account credentials, or personal information. Avoid logging full menu payloads or unrelated data.
6. **Maintainability:** keep API transport, parsing, coordinator behavior, entities, and presentation concerns appropriately separated.
7. **Graceful degradation:** unsupported or missing menu data should not be misrepresented as a valid meal or a successful empty response.

## In scope

- LINQ Connect public menu retrieval and response validation.
- Date normalization, meal filtering, menu parsing, menu-group normalization.
- Sensor and calendar entities.
- Config flow, options, polling, error handling, and Home Assistant compatibility.
- HACS packaging, documentation, tests, release workflow, and the existing dashboard card.
- New features explicitly evaluated and accepted into the roadmap.

## Out of scope unless separately approved

- Student or family account access, authentication, or private student records.
- Attendance, grades, balances, payments, or other district systems.
- Claims that a menu item is allergen-safe or suitable for an individual without authoritative source data and an explicitly designed safety model.
- Automated ordering, meal selection, payment, or actions against school systems.
- Expanding to other districts as though their LINQ configurations and response formats are already verified.

## Compatibility constraints

- Keep `linq_shelley` as the integration domain.
- Treat existing entity IDs, device identities, config-entry behavior, and dashboard card interfaces as compatibility surfaces.
- Any breaking change requires a migration plan, tests, documentation, and explicit approval.

## Definition of done

A feature or fix is complete only when:
- requirements and acceptance criteria are documented;
- implementation and regression tests are complete;
- relevant automated checks pass on the exact commit;
- README/changelog/status/checklist/log are updated as appropriate;
- remaining limitations and required real-installation checks are stated;
- no unverified behavior is presented as confirmed.
