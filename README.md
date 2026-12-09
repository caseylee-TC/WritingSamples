# WritingSamples
Here are the links to my curated collection of my past works for companies I've worked before.


## Esri
I worked as a content developer to write weekly technical articles for their support knowledge base. We look through the support cases from their support backend, and identify issues faced by customers that have been resolved by our support staff to become topics for our articles. This would then create a knowledge base so that future similar cases that our support staff would encounter would be able to reference customers to directly, and reduce the overall calls coming in to our support.

Our articles are researched, reproduced which required trained familiarity with Esri products, written in certain templates for standardized style, tested by technical editors, and verified by a copy editor before publishing. I eventually transitioned to a copy editor from my content developer role, gatekeeping and ensuring that articles written by our content developers abide by our writing standards, and have passed all checks before being published on the support knowledge base.

Here are some of my sample work I've written as a content developer (Links are verified as of 10th August 2026. Certain links may be broken if the content is archived): 
- [How To: Download and install an Esri software ISO file](https://support.esri.com/en-us/knowledge-base/how-to-download-and-install-an-esri-software-iso-file-000018784)
- [How To: Turn on debug mode in logs for Drone2Map for ArcGIS](https://support.esri.com/en-us/knowledge-base/how-to-create-an-outline-around-features-000015558)
- [Error: The network dataset has no edge elements. It may be unbuilt](https://support.esri.com/en-us/knowledge-base/error-the-network-dataset-has-no-edge-elements-it-may-b-000014772)
- [Error: WARNING 000564: Input feature 0: falls outside of output geometry domains](https://support.esri.com/en-us/knowledge-base/error-warning-000564-input-feature-0-falls-outside-of-o-000014168)
- [Problem: Unable to save the settings of a hosted feature layer after enabling editing](https://support.esri.com/en-us/knowledge-base/problem-unable-to-save-the-settings-of-a-hosted-feature-000018526)
- [Problem: Analyzing a layer to be published as a feature service with the Sync capability causes an error](https://support.esri.com/en-us/knowledge-base/problem-analyzing-a-layer-to-be-published-as-a-feature--000013661)
- [FAQ: How is traffic data calculated in the ArcGIS Online World Traffic Service?](https://support.esri.com/en-us/knowledge-base/faq-how-is-the-traffic-data-calculated-in-the-world-tra-000016273)
- [FAQ: What are some best practices for raster storage?](https://support.esri.com/en-us/knowledge-base/faq-what-are-some-best-practices-for-raster-storage-000014454)

## Digital Route
In Digital Route, I was an embedded technical writer in several development teams, documenting whatever documentation changes that is required as they develop issues in their respective swimlanes. Adopting the scrum methodology of software development, I attended daily standups with the development teams, tracked ongoing development issues, identified if there were any documentation requirements to be made, communicated with developers and other relevant stakeholders (this can vary from the product owner to customer-facing implementors) to review and verify the documentation, and overseeing the publication of documentation to its latest state upon release.

Since most of my time there was documentation maintenance, it is quite difficult to showcase my documentation work done during my time at Digital Route for their range of Usage products ([MediationZone](https://infozone.atlassian.net/wiki/spaces/MD95/overview), [Usage Engine Private Edition](https://infozone.atlassian.net/wiki/spaces/UEPE5D/overview), [UsageCloud](https://infozone.atlassian.net/wiki/spaces/DAZ/overview). However, there are occasions when I have to create new documentation for new features that were developed. Below is one such documentation that I've created to be added as part of the user manual for [UsageCloud](https://infozone.atlassian.net/wiki/spaces/DAZ/overview)

- [Deploy](https://infozone.atlassian.net/wiki/spaces/DAZ/pages/1167884329/Deploy)
  - [Deploying a stream or stream group](https://infozone.atlassian.net/wiki/x/KIC0RQ)
  - [Undeploying a stream or stream group](https://infozone.atlassian.net/wiki/x/MACmRQ)
 
## Open Source contributions (last updated 9th December 2026)
I have also contributed documentation work to open source projects on GitHub. You may also read the attached case study link in each project to read a more detailed breakdown of how I resolved their documentation issues.

<!-- CONTRIBUTIONS:START -->
- [Aegis](https://github.com/antropos17/Aegis) ([Case Study](OpenSourceContributions/aegis.md))
    - I wrote a user guide for the **Compare a returned result** control in Aegis, a Windows app that monitors local AI agents. It explains how to import a result and read the **Changes** and **Coverage** sections, and what the comparison cannot check.
- [Avenx-JS](https://github.com/Avenx-JS/avenx-js) ([Case Study](OpenSourceContributions/avenxjs.md))
    - I documented the public exports of three plugins for Avenx.js, a JavaScript framework, and added a test to each plugin that fails when an export is neither documented nor marked internal. I wrote new sections in the charts, i18n and persistence guides, and I marked eleven chart helper functions as `@internal` in the type file. I did this with Claude's help, and I checked its work against the plugin source and by running every example myself.
- [Commune](https://github.com/Haseeb-MernStack/commune) ([Case Study](OpenSourceContributions/commune.md))
    - I wrote an OpenAPI 3.1 reference by hand for Commune's API, covering 87 operations in 14 groups. I checked sign-in rules and rate limits against the code and listed where the existing docs disagreed with it.
- [Floe](https://github.com/jannskiee/floe) ([Case Study](OpenSourceContributions/floe.md))
    - I added a section to Floe's relay docs that lists the addresses and ports a firewall has to allow for its secure file transfers. I checked each address, port and claim against the code and cited the source of each in the pull request.
- [Kamra PMS](https://github.com/Kamra-PMS/kamra-pms) ([Case Study](OpenSourceContributions/kamrapms.md))
    - I wrote a step-by-step tutorial for Kamra PMS, an open-source hotel management system, that shows Python developers how to build, register and test a country pack, the module that sets each country's tax and invoice rules.
- [Lithent](https://github.com/superlucky84/lithent) ([Case Study](OpenSourceContributions/lithent.md))
    - I added a Server Rendering guide page to the documentation site of Lithent, a lightweight virtual DOM library. It has server and client examples and an API table, and is registered under English and Korean routes.
- [Loom](https://github.com/ClickHouse/loom) ([Case Study](OpenSourceContributions/loom.md))
    - I added a Python call example for the `code.bisect_candidates` operation to the docs of Loom, ClickHouse's memory and code-index service for AI agents. I also noted the PR history it needs and that its score ranks candidates without proving a cause.
- [Neo.mjs](https://github.com/neomjs/neo) ([Case Study](OpenSourceContributions/neo.md))
    - I added a section about the grid's header command menu to the Grids guide of Neo.mjs, a JavaScript application engine. The section explains how to turn the menu on, change its commands and use it alongside the value filter menu. It includes a live preview that readers can click and a link to a fuller example. I wrote it with Claude's help, then edited and checked the work.
- [prod-forge/terraform](https://github.com/prod-forge/terraform) ([Case Study](OpenSourceContributions/prod-forge.md))
    - I corrected an RDS connections alarm in this AWS Terraform setup whose text said "about 80%" for both environments, which is only right for dev. I fixed the wording across the alarm, variables and comments, and regenerated the module READMEs with terraform-docs.
- [Softagon Relay](https://github.com/SoftagonSistemas/whatsapp-gateway-relay-softagon) ([Case Study](OpenSourceContributions/whatsapp-gateway-relay-softagon.md))
    - As a native speaker, I reviewed the Malay console text and documentation of Softagon Relay, a WhatsApp gateway, so they read as natural Malaysian Malay rather than Indonesian. I kept technical terms, translation keys and placeholders unchanged.
- [Tracekit](https://github.com/Cygnux-Labs/Tracekit) ([Case Study](OpenSourceContributions/tracekit.md))
    - I wrote an API reference for the signer's HTTPS RPC in Tracekit, a tool that records what AI agents do as signed logs. I also wrote a script that generates the field tables from the code and a test that fails when the page is out of date.
- [Trail · 研迹](https://github.com/ydflow/Trail) ([Case Study](OpenSourceContributions/trail.md))
    - I wrote an English first-pull-request guide for Trail · 研迹, a local-first AI investment research desktop app whose contributing guide was only in Chinese. I translated its rules and PR template, checked them against the project's workflows and included a sample report from a test I ran offline.
<!-- CONTRIBUTIONS:END -->

