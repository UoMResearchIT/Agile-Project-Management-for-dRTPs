<!--
SPDX-FileCopyrightText: 2024 - 2026 University of Manchester

SPDX-License-Identifier: apache-2.0
-->

# RSE-Repository-Template
This is a template repository to be used as the base for all new repos created for RSE projects. It comes with a set of default issues types and settings to ensure a standardised setup compliant with the department process.

> [!IMPORTANT]
> How we use GitHub, including how to name repositories, branches and projects, is set out in the [RSE Agile Methods Handbook](https://livemanchesterac.sharepoint.com/:b:/r/sites/UOM-ITS-Research-IT/Shared%20Documents/RSE%20Team/Read-Only/Policies%20and%20Processes/RSE_Agile_Methods_Handbook.pdf?csf=1&web=1&e=CNE4Nm). This README only explains how to set up and use this template. If the two ever disagree, the handbook takes precedence.

# What's Included

## Checks
These workflows run on every pull request and fail if something needs fixing. A failing check doesn't block merging unless it's made a required status check, but please fix it rather than merge around it.

| Workflow | What it checks | More detail |
| --- | --- | --- |
| `naming-conventions.yml` | The repository name is Capitalised-Hyphenated and the branch name is lowercase-hyphenated. The repository name is also checked when a branch or tag is created. | [Naming Conventions](#naming-conventions) |
| `check-ruleset.yaml` | The repository's branch protection ruleset matches the standard one. Also runs on every push to `main`. | [Branch Protection Ruleset](#branch-protection-ruleset) |
| `license-copyright-add.yml` | Every file has a licence and copyright header. If not, it suggests the fixes on a separate branch. | [GitHub Action for License and Copyright checks](#github-action-for-license-and-copyright-checks) |

None of these run on pull requests from Dependabot.

## Not Included
A new repository doesn't get the branch protection ruleset from the template, as GitHub doesn't copy rulesets, and `check-ruleset.yaml` only checks the ruleset; it can't create it. Until you [import it](#branch-protection-ruleset), its rules (such as requiring a reviewed pull request to merge, and the branch naming rule) aren't applied and the check will fail.

## Defaults
These are set up for you, but nothing checks that they're used.

| File | What it does |
| --- | --- |
| `.github/ISSUE_TEMPLATE/` | Issue forms for a **Bug Report**, **User Story**, **New Task** and **Epic**. Each sets the matching organisation issue type. Blank issues are turned off, and security problems are directed to Connect. |
| `.github/PULL_REQUEST_TEMPLATE.md` | A pull request description template with a review checklist for authors. |
| `.github/dependabot.yml` | Weekly pull requests to update the GitHub Actions used by the workflows. See [Dependabot](#dependabot). |
| `LICENSE` | The Apache v2.0 licence. See [Licensing and Copyright](#licensing-and-copyright). |
| `.licenseignore`, `.extraformats` | Settings for the licence check. See [Ignoring Files](#ignoring-files) and [Adding Additional File Types](#adding-additional-file-types). |

## Stack-Specific Templates
If your project uses one of these tech stacks, a stack-specific template may be a better starting point:

- [Java-Web-Template](https://github.com/UoMResearchIT/Java-Web-Template)
- [MDS-Repository-Template](https://github.com/UoMResearchIT/MDS-Repository-Template)
- [Python-CLI-Template](https://github.com/UoMResearchIT/Python-CLI-Template)
- [RSE-R-Shiny-Template](https://github.com/UoMResearchIT/RSE-R-Shiny-Template)
- [Streamlit-App-Template](https://github.com/UoMResearchIT/Streamlit-App-Template)
- [Wagtail-And-Django-Stack](https://github.com/UoMResearchIT/Wagtail-And-Django-Stack)

These are maintained separately and may not include everything in this template. Before relying on one, check that it has the checks and defaults described above, and copy over any that are missing.

# Immediate Set Up
The following steps will need to be performed immediately after creating the new repository to complete the set up.

## Define or Link a Project
If you don't have a [project](https://github.com/orgs/UoMResearchIT/projects) set up already, define one for this repository using the [departmental template project](https://github.com/orgs/UoMResearchIT/projects/33), and name it as described in the handbook. If you have one already, link it so that it is the default project for this repository.

## Naming Conventions
The repository and branch names must follow the naming conventions in the handbook. The `naming-conventions.yml` workflow checks them on every pull request, and the check will fail if they don't match.

## Branch Protection Ruleset
The first thing to do after creating your new repository from this template is to head to `Settings -> Rules -> Rulesets` then choose `Import Ruleset`. You will then need to import the `Key Branch Protection Rules.json` ruleset which is located in the RSE Team SharePoint under [`RSE Team -> Read-Only -> Tools`](https://livemanchesterac.sharepoint.com/sites/UOM-ITS-Research-IT/_layouts/15/download.aspx?UniqueId=b55bbc9bc39b4be29dafaa09b9359b48&e=B6kYNZ).

**This ruleset is designed to enforce the GitFlow development process described in the handbook. Please do not relax or disable these rules unless exceptional circumstances dictate it e.g. if an existing CI integration requires a rule to be relaxed.**

The `check-ruleset.yaml` workflow checks that your repository's ruleset matches the standard one. If your project has agreed to differ on a particular setting (for example, turning on code owner review), you can tell the check to skip that setting by uncommenting the `with:` and `ignore` lines in the workflow and listing the setting's name, e.g. `ignore: '["require_code_owner_review"]'`. Use the name as it appears inside the rule's `parameters` in the ruleset JSON, without the rule's name in front.

The standard ruleset the workflow checks against is published in the public [`UoMResearchIT/actions`](https://github.com/UoMResearchIT/actions/tree/main/.github/standard-ruleset) repository, so the check needs no extra secrets and works in any organisation, not just `UoMResearchIT`. That copy only lists the rules themselves, so it can't be imported directly; import the SharePoint file above. If the check reports a difference you didn't expect, compare your ruleset with [`ruleset.json`](https://github.com/UoMResearchIT/actions/blob/main/.github/standard-ruleset/ruleset.json).

## Dependabot
`.github/dependabot.yml` asks [Dependabot](https://docs.github.com/en/code-security/dependabot) to check weekly for newer versions of the GitHub Actions used by the workflows, and to open a pull request for each update. Review and merge these like any other pull request. If your project uses a package manager (such as `pip` or `npm`), you can add it to the same file so that your dependencies are kept up to date too.

## Licensing and Copyright
Our team policy on software licensing and copyright can be found in the `RSE_Department_Ops_Policies.pdf` document, located in the RSE Team SharePoint under [`RSE Team -> Read-Only -> Policies and Processes`](https://livemanchesterac.sharepoint.com/:b:/r/sites/UOM-ITS-Research-IT/Shared%20Documents/RSE%20Team/Read-Only/Policies%20and%20Processes/RSE_Department_Ops_Policies.pdf). This policy is summarised below for convenience. If any discrepancies between the two arise then the policy document takes precedence over this readme file.

### Default License and Copyright
The default licence for an RSE project is the [Apache v2.0](http://www.apache.org/licenses/LICENSE-2.0) licence, a copy of which is provided in the file LICENSE. The customers licensing preference should have been gathered during the requirement gathering stage of the project; ask your project manager if this differs from the default.

Unless the project owners have made other agreements, the copyright of all works belongs to the University of Manchester. Check with your project manager to ensure that this is the case. Guidance on copyright issues are available from the [University of Manchester library](https://subjects.library.manchester.ac.uk/copyright/research).

### How to include the License and Copyright
#### File Headers
To state the copyright, and use the Apache v2.0 licence, you should include the following text as a comment at the head of every source file you write:
```
   SPDX-FileCopyrightText: [yyyy] University of Manchester

   SPDX-License-Identifier: apache-2.0
```
Replace `[yyyy]` with the year that the code was first written.  You don't need to update the year by hand after that: when a file is changed in a later year, the licence check described below turns the year into a range (e.g. `2024 - 2026`). Files that aren't changed keep their original year. This is expected, as the year records when the work was created or changed, not the current year. Both forms are allowed by the policy.  The License Identifiers that are supported can be found in the [SPDX License Documentation](https://spdx.dev/learn/handling-license-info/).

#### Extra License File
In files which do not support the addition of comments (such as binary files), this can instead be included in an additional file adjacent to the original file with the same name followed by a .license extension, and containing just the lines above (e.g. a file called cat.jpg would have a licence file cat.jpg.license).  

### GitHub Action for License and Copyright checks
Note that there is a GitHub action in this repository that will check that all files have the above annotations or .license file associated with them, every time a pull request is updated.  If any are missing or need updating, the action fixes them on a temporary branch named `add-license-headers-to-<your-branch>-...`, and the check fails until you merge those changes into your branch.  A link to review the changes and open a PR for them is added as a comment on your pull request, and as a commit comment, which will be e-mailed to you if you have GitHub set up to send you notifications in this way. The PR comment is removed once the check passes, and the temporary branch is replaced each time the check runs, so add any further commits to your own branch. You should check the details of the suggested changes carefully to ensure it has done the right thing; any corrections can be made before merging, or can be done manually in the original branch if preferred.  

If the licence and/or copyright differs from the default, the action will have to be told about it.  In `.github/workflows/license-copyright-add.yml`, uncomment the `with:` block and set the licence, using the appropriate identifier from the [SPDX License List](https://spdx.org/licenses/), and the copyright holder:
```yaml
    uses: UoMResearchIT/actions/.github/workflows/apply-reuse.yml@main
    with:
      license: mit
      copyright-holder: "Someone Else"
```
Leave out either line to keep its default (`apache-2.0` and `University of Manchester`).

#### Adding Additional File Types
If the GitHub Action doesn't recognise a file format, it will generally add a `.license file`.  If you would prefer the license information to go into the file and you think it should be recognised, you can update the `.extraformats` file in the root of the repository with this information.  This file is formatted as a JSON dictionary, with the key being the filename or wildcard to match, and the value being one of the formats (see below for a list of formats supported).  For example, the following will recognise files with a cwl extension, and requirements.txt as python files, and so expect comments and put comments in using the python comment style:
```
{
"*.cwl": "python",
"requirements.txt": "python"
}
```
Note that this will look at the filename only, and won't work if you try to add a folder into the path. If you wish to add specific files (or wildcards) within folders, just put the filename.

#### Ignoring Files
If there are files that should not have a license on them and can therefore be ignored, the `.licenseignore` file in the root of the repository can be edited.  This follows the same standard as the `.gitignore` file format.

> [!NOTE]
> This should usually only be used for generated files that nonetheless need to be checked into the repository, where there's no reasonable human-input in their creation. _Almost all files should have a copyright notice._

#### Format names supported
The following is a list of formats that you can put in the `.extraformats` file for recognition by the license annotation tool:
 - `aspx`
 - `bat`
 - `bibtex`
 - `blazor`
 - `c`
 - `cpp`
 - `cppsingle`
 - `django`
 - `f`
 - `f90`
 - `ftl`
 - `handlebars`
 - `haskell`
 - `html`
 - `jinja`
 - `julia`
 - `lisp`
 - `m4`
 - `ml`
 - `plantuml`
 - `python`
 - `rst`
 - `semicolon`
 - `tex`
 - `man`
 - `vst`
 - `vim`
 - `xquery`

If there's a comment format that isn't supported, [file a PR](https://github.com/UoMResearchIT/reuse-tool/pulls). Adding formats is fairly easy.

## Setup `.gitignore`
Setup `.gitignore` according to your project needs, see `.gitignore` templates [here](https://github.com/github/gitignore/tree/main).

## Alter this README!
Just because you've used the template to make the repository doesn't mean that you shouldn't alter this `README.md` to describe a basic description of the real contents of the code (or issues, for issue-only use). Make fixing that your first Pull Request!

# Suggest Improvements
Please feel free to suggest improvements:

- **This template** (issue forms, workflows, README): raise an issue in [this repository](https://github.com/UoMResearchIT/RSE-Repository-Template/issues).
- **How we work** (naming, branching, process): raise an issue in [RSE-Continuous-Improvement](https://github.com/UoMResearchIT/RSE-Continuous-Improvement/issues) with the `handbook` label.

If a change affects both, such as a new naming rule that the workflows need to check, start with the handbook so that the template follows it.
