# Mermaid layout: external references

These references explain the layout engines and Mermaid's integration. Check
the documentation and source for the Mermaid version under test before relying
on a setting: an option supported by ELK or Dagre is not necessarily exposed
or used by Mermaid.

- [ELK Layered overview](https://eclipse.dev/elk/blog/posts/2025/25-08-21-layered.html)
  explains cycle breaking, layer assignment, crossing minimization, node
  placement, and edge routing. Use it to identify which phase may be relevant
  to a layout problem.
- [ELK Layered reference](https://eclipse.dev/elk/reference/algorithms/org-eclipse-elk-layered.html)
  lists supported graph features and options, including self-loops, edge labels,
  ports, and compound graphs.
- [ELK layout options](https://eclipse.dev/elk/reference/options.html) indexes
  options available in ELK itself; check Mermaid's integration before assuming
  an option can be set in a diagram.
- [Dagre wiki](https://github.com/dagrejs/dagre/wiki#configuring-the-layout)
  describes its layout configuration and design, including direction, spacing,
  and ranking.
- [Mermaid layout documentation](https://github.com/mermaid-js/mermaid/blob/develop/docs/config/layouts.md)
  describes Mermaid-facing layout selection and configuration. The `develop`
  branch may differ from the versions tested by this project.
- [Mermaid ELK work tracker](https://github.com/mermaid-js/mermaid/issues/8709)
  links to issues and proposed changes involving spacing, subgraphs, arrowheads,
  and self-loops. Check each change's status and release before applying it to a
  tested version.

For r2.5.0, use these sources to investigate the collapsed class loop and
understand layout tradeoffs. Continue to verify the actual SVG and host renders:
Mermaid's drawing code, styling, and fonts can also affect the result.
