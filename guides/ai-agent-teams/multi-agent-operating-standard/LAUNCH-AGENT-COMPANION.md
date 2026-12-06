# Use This Guide With launch-agent

Use the installed skill and this guide in the same build conversation. Do not run two separate interviews or build competing coordinators.

| launch-agent phase | Apply it to this build |
| --- | --- |
| Interview and plan | Understand the business task; inventory existing agents; define the workflow and outcome |
| Stage and launch | Create the overview and coordinator; register or create agreed specialists; verify communication and permissions |
| Grade and iterate | Run a real workflow and boundary tests; save evidence; repair within three build cycles |
| Run without you | Document on-demand use, or test an explicitly chosen trigger and delivery route |
| Wrap-up | Refresh status, show outputs, complete run/stop/recovery instructions and next versions |

The skill supplies the build process. [BUILD-GUIDE.md](BUILD-GUIDE.md) and its references supply the multi-agent requirements. The user supplies business decisions. The runtime and existing workspace policies determine what can be executed. Resolve conflicts using the environment's instruction hierarchy; do not weaken existing permissions to satisfy a template.

## Preserve the skill's useful behaviour

Ask one question cluster at a time. Start with the business task and one open follow-up before suggesting a team. Use the environment's question interface when available, otherwise ask in chat. Show the small plan for approval, then build. Keep the build sheet current and do not ask again for settled decisions.

Use a real input and 3–6 binary outcome criteria. Keep credentials out of chat. Ask where output belongs; do not assume the user wants files only. If a destination is approved and available, connect and test it. Treat schedules as optional unless the user requested recurring operation.

Generate and open the skill's overview after the plan is approved, before staging the remaining implementation. Add roster, current owner, communication route, enforced controls, run status and evidence links to its usual view. Label a static page as a snapshot; do not imply it updates itself.

## Platform-specific instructions

The original `launch-agent` skill is OpenClaw-oriented. Its old examples are not a reason to migrate a user or copy outdated commands. Check installed tool schemas and current official documentation for the selected runtime. In particular, verify sandbox behaviour, permissions and scheduling rather than inheriting broad example defaults.

For this build, select each worker's minimum required tools after its job is known. A skill file or role prompt does not itself enforce an access boundary. Use actual runtime restrictions and document gaps.

## If the skill is not installed

First explain that it is missing. Use the same guided sequence in this file as project/chat instructions if the user agrees, or help them use an existing supported installation route. Do not claim the original skill was installed by attaching this guide. Do not install unknown community code or buy a service without approval.

If the user wants the full skill, use the copy in this repo's `skills/launch-agent` folder. This guide adds the companion guide and original templates for this build and does not modify `launch-agent`.
