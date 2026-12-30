# SharePoint

In SharePoint the summary is a list with one row per project, and it can email you when a review is due. If you use Confluence too, start with `06-setup-confluence.md`, which says what goes where, then follow steps 1, 2 and 8 here, and all of "Releases and reviews".

## Setup

1.  For the main workbook, create one site for each product, platform and programme, and one for the company. Give them all to the same group of people.
2.  For each restricted workbook, create separate sites with their own group, and fill in an access page there. Don't rely on a folder with changed permissions: people added to the folder above it later can still end up with access.
3.  Create a **Projects** list on the company site, with a column for each line in the first block of the front page template. Make "Review by" a date column, and add a link to the front page. Each restricted workbook has its own list, on its own site.
4.  Make a view grouped by portfolio and sorted by review date. That view is the summary.
5.  Keep status, next action and review date in the list only. The front page holds the rest, so nothing is typed twice.
6.  On the list, choose **Automate**, then **Set a reminder**, and pick "Review by".
7.  Create a **Decisions** list with columns for the decision, why, revisit if, status and what it replaces. Turn on versioning.
8.  Create a **Platform releases** list: platform, release, stage, what it contains, and which products use it.
9.  Build one front page, then save it as a page template. Add one library called Inbox to each workbook, for anything with no place yet.

## Releases and reviews

- Add number, revision, state, "released for", "applies to", author, and approval name and date as columns on the document library.
- In [Versioning settings](https://support.microsoft.com/en-us/office/set-up-versioning-on-a-list-or-library-1555d642-23ee-446a-990a-bcab618c7a37), require content approval and use major and minor versions. Readers then see the approved major version while the next revision is a draft.
- When two product releases need different approved revisions, keep them as separate files.
- Keep a review pack as a list of documents with their version numbers. Set it to read-only once it is frozen, and keep the review record separately.
- Keep each workbook's external sharing list on its own site. Send people outside a copy, not a link to the library.

## Your AI agent

Paste the rules into the Copilot agent's own instructions, which allow up to 8,000 characters. Microsoft warns against keeping instructions in SharePoint documents: the agent may block or alter them, and anyone who can edit the file could change how it behaves. Then add the site and the Projects list as its knowledge. Never give one agent sites from two workbooks.

If agents aren't allowed to open your sites yet, use `08-sharing-by-hand.md` instead.

## What changes

| Part | Compared with Git |
|---|---|
| Summary | You update a row, not a page |
| Overdue checks | Better: reminders arrive by email |
| Decisions | A list suits short ones. Link to a page when the reasoning is long |
| History | Kept per page and per list item |
| Raw data | A document library with restricted editing |
| Where-used and test tables | A list each, for a handful of products. Beyond that, use a parts system |

## Sources

Read as search extracts on 27 December 2026. Your administrator may have some of these features turned off.

- [Set a reminder flow](https://support.microsoft.com/en-us/sharepoint/lists/documents-and-library/set-a-reminder-flow)
- [Page templates](https://support.microsoft.com/en-us/sharepoint/sites-pages/page-templates-in-sharepoint)
- [How versioning works](https://support.microsoft.com/en-US/SharePoint/lists/documents-and-library/how-versioning-works-in-lists-and-libraries)
- [Copilot agent instructions](https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/declarative-agent-instructions)
- [Copilot agent knowledge](https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/agent-builder-add-knowledge)
- [Folders with their own permissions](https://learn.microsoft.com/en-us/answers/questions/5736175/permissions-inheritence-(when-disabled)), an answer on Microsoft's Q&A site
