import { visit } from 'unist-util-visit';

const FOOTNOTE_PATTERN = /\[\^(\d+)\]/g;

/**
 * Converts inline [^N] markers into MDX footnote link components.
 */
export function remarkFootnoteRefs() {
  return (tree) => {
    visit(tree, 'text', (node, index, parent) => {
      if (!parent || index === undefined || !FOOTNOTE_PATTERN.test(node.value)) {
        FOOTNOTE_PATTERN.lastIndex = 0;
        return;
      }

      FOOTNOTE_PATTERN.lastIndex = 0;
      const value = node.value;
      const parts = [];
      let lastIndex = 0;
      let match;

      while ((match = FOOTNOTE_PATTERN.exec(value)) !== null) {
        if (match.index > lastIndex) {
          parts.push({ type: 'text', value: value.slice(lastIndex, match.index) });
        }
        parts.push({
          type: 'mdxJsxText',
          name: 'FootnoteLink',
          attributes: [
            {
              type: 'mdxJsxAttribute',
              name: 'id',
              value: Number(match[1]),
            },
          ],
          children: [],
        });
        lastIndex = match.index + match[0].length;
      }

      if (lastIndex < value.length) {
        parts.push({ type: 'text', value: value.slice(lastIndex) });
      }

      parent.children.splice(index, 1, ...parts);
      return index + parts.length;
    });
  };
}
