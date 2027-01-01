---
name: release-docs
description: Add a new version to documentation that keeps several released versions, and protect the old ones. Use when preparing documentation for a release or when a task touches a frozen version.
---

# Release a version of the documentation

## Frozen versions

A released version describes what its users have. Do not improve, lint or reformat it. Change it only when a task names the version and the error.

## Plan

The Architect splits a release in this order:

1. One task for the Builder: create the version with the project's script.
2. Tasks for the Writer, one for each set of pages that changes, without shared paths.
3. One task for the pages that all products share, such as the start page, the overview and the list of releases.
4. If examples or tutorials follow the newest version, one task to check them against it.

## Create the version

1. Use the project's script. If there is none, ask for a task to write one. Copying by hand misses places.
2. If the script can show its changes first, do that and compare them with the task.
3. Check every place that names a version: the version list, the navigation, the release notes, compatibility tables, redirects and tests. All of them change in one commit.
4. Check that no older version changed, apart from the additions that the script makes on purpose.

## Write the content

- Release notes have one section per version, newest first: new, changed, fixed, known problems. Take every entry from the release's sources.
- Replace every placeholder that the script left, such as a date or a name. If a value is not known yet, use `TODO(FACT: ...)`.
- Search the whole project for the old version number. Decide for each place whether it means "the newest" or that one version.
