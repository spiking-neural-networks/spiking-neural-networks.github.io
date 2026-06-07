import { references } from '../data/references';

interface Props {
  id: number;
}

export function FootnoteLink({ id }: Props) {
  const ref = references[id];
  if (!ref) {
    return (
      <sup className="footnote-link" id={`fnref-${id}`}>
        [{id}]
      </sup>
    );
  }

  return (
    <sup className="footnote-link" id={`fnref-${id}`}>
      <a href={`#ref-${id}`} title={ref.label}>
        [{id}]
      </a>
    </sup>
  );
}
