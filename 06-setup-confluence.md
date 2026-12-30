# Confluence

Confluence suits this method well, because a report page can build the summary from the front pages.

## Setup

1.  For the main workbook, create one space for each portfolio, each shared platform, the programmes and the company. Give them all to the same group of people. If you can't create spaces, use parent pages.
2.  For each restricted workbook, create separate spaces with their own group, and fill in an access page there. Don't rely on a restricted page inside an open space: Confluence Cloud has no built-in report of who can see each page.
3.  On each front page, put the first block of the template in a **Content Properties** macro. Older versions call it Page Properties.
4.  Label every front page `project-front-page`. Add a second label for its portfolio.
5.  On the summary page, add a **Content Properties Report** for that label, limited to this workbook's spaces. Show kind, stage, status, next action, owner and review date.
6.  Label decisions `decision` and give them their own report in the same way.
7.  Save the templates in Confluence. This needs space admin rights. Without them, keep a blank page and copy it. Add one page called Inbox to each workbook, and put anything with no place yet underneath it.

## Releases and reviews

- Keep approved documents in the drawing vault, quality system or a SharePoint library, and link to them. If they have to live in Confluence, keep drafts and approved copies as separate pages under separate parents.
- Put revision, state and "released for" in the Content Properties block. A report on state shows what is waiting for approval.
- In a review pack, write down each page's version number, because an ordinary link opens the latest version.
- Keep the review record on a second page, so the frozen pack never changes.

## If you use SharePoint as well

Split the work once, so nothing is typed twice. Pages people write go in Confluence, and files go in SharePoint. Each workbook's spaces and sites use the same group of people.

| Confluence | SharePoint |
|---|---|
| Front pages and the summary | Controlled documents, drafts and approved |
| Decisions, findings and notes | Files that are records, such as test data, photos, certificates and build records |
| Review packs and review records | Lists: platform releases and external sharing |

Code stays in a code repository, linked from the front page.

Status, next action and review date live only on the Confluence front page. That gives up SharePoint's reminder emails, so check the summary monthly.

## Your AI agent

In a Rovo agent, paste the rules into its instructions, and limit its knowledge to the project's space. Never give one agent spaces from two workbooks. Other agents can connect through Atlassian's own connectors, if your company allows it.

If agents aren't allowed to open your spaces yet, use `08-sharing-by-hand.md` instead.

## What to check each month

No tool does this for you in Confluence, so sort the reports and look for:

- front pages past their review date, or with no owner
- decisions with no "revisit if"
- document numbers used twice
- anything that has been in the inbox for over a month
- documents still marked unconfirmed
- open pages that mention restricted work
- people in a restricted group who should have left it.

## What changes

| Part | Compared with Git |
|---|---|
| Summary | Easier: it updates when a front page changes |
| History | Each page keeps its own versions, but there is no single history for the whole project |
| Overdue checks | By eye, using the monthly list above |
| Search | Built in, but it doesn't rank approved pages above drafts. Put the state in the title of a draft |
| Where-used and test tables | No built-in way to join them. Keep each as one table, or have someone build it |

## Sources

Read as search extracts on 27 December 2026. Menus may differ in your version.

- [Content properties macro](https://support.atlassian.com/confluence-cloud/docs/insert-the-page-properties-macro/)
- [Content properties report](https://support.atlassian.com/confluence-cloud/docs/insert-the-page-properties-report-macro/)
- [Create a template](https://support.atlassian.com/confluence-cloud/docs/create-a-template/)
- [Version history](https://support.atlassian.com/confluence-cloud/docs/create-edit-and-publish-a-page/)
- [Knowledge sources for Rovo](https://support.atlassian.com/rovo/docs/knowledge-sources-for-agents/)
- [Permissions and restrictions](https://confluence.atlassian.com/doc/permissions-and-restrictions-139557.html)
- [Checking who can see each page](https://community.atlassian.com/forums/Confluence-Cloud-Admins-articles/How-to-audit-who-can-view-and-edit-every-page-in-Confluence/ba-p/3265761), an Atlassian community article
