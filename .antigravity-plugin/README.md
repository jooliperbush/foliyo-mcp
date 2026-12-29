# Foliyo for Google Antigravity

Publish reports, proposals and presentations made with AI as branded client pages, update the same link, and see if it was opened.

Foliyo turns reports, proposals, research and updates into branded hosted pages. Choose a sender and a client design guide, publish a stable link, control access, update the page later at the same link, and see engagement from your AI assistant.

## Requirements

- Google Antigravity (Antigravity App, Antigravity CLI or Antigravity IDE).
- A Foliyo account (https://foliyo.io). Free plan available; a Foliyo account is required to publish.
- A browser, to complete Foliyo's OAuth sign-in when the connection first runs.

## What is included

- **Foliyo MCP server**: hosted, remote, Streamable HTTP at `https://foliyo.io/mcp`. Sign-in is OAuth with PKCE and dynamic client registration, so there is no API key to enter.
- **Foliyo skill** (`skills/foliyo/SKILL.md`): guides the assistant through creating, branding, publishing, updating and checking Foliyo pages, including asking for the format, audience, brand, sender and access choices before publishing.
- **Client deliverable review skill** (`skills/client-deliverable-review/SKILL.md`): reviews a proposal, report, update or presentation before delivery. This skill works without a Foliyo account and does not publish or contact anyone.

## Install

From the Antigravity Marketplace, once listed:

```sh
agy plugin install foliyo@antigravity-plugins-partners
```

From this repository, before it is listed:

```sh
agy plugin install https://github.com/jooliperbush/foliyo-mcp
```

Then open the Foliyo connection and complete the browser sign-in when Antigravity asks for authorization.

## Try it

> Review this client report against the source metrics before I send it.

> Create a Foliyo for this client proposal. Use the client's website as the design reference.

> Update that Foliyo with the revised timeline.

> Which of my Foliyos have been read?

Publishing asks you to confirm first. Notification email is only sent when you ask for it. Detailed readership analytics and email gates need Foliyo Pro.

## Data and permissions

The plugin connects only to `https://foliyo.io/mcp` and Foliyo's OAuth endpoints on `https://foliyo.io`. It has no hooks, installers, local executables or telemetry. Document content and the branding, recipient and sharing settings you choose are sent to Foliyo when you ask it to publish or update a page. Credentials stay in Antigravity's credential storage.

## Links

- Website: https://foliyo.io
- Setup guide: https://foliyo.io/integrations
- Support: https://foliyo.io/support (email: hello@foliyo.io)
- Privacy: https://foliyo.io/privacy
- Terms: https://foliyo.io/terms
- Source: https://github.com/jooliperbush/foliyo-mcp (MIT)
