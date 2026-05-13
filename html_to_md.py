from pathlib import Path
import re

from bs4 import BeautifulSoup, NavigableString


BLOCK_TAGS = {
    'article',
    'aside',
    'blockquote',
    'div',
    'footer',
    'header',
    'li',
    'main',
    'nav',
    'p',
    'section',
}


INLINE_TAGS = {'b', 'strong', 'i', 'em'}


def normalize_whitespace(text):
    return re.sub(r'\s+', ' ', text or '').strip()

def html_to_markdown(html_content):
    soup = BeautifulSoup(html_content, 'html.parser')
    
    # Remove script and style elements
    for s in soup(['script', 'style']):
        s.decompose()

    # Remove the tab bar chrome so the markdown focuses on the documentation content.
    for selector in ['lightning-tab-bar', '.slds-tabs_default__nav', '.slds-tabs_default__overflow-button']:
        for node in soup.select(selector):
            node.decompose()

    def process_element(element):
        if isinstance(element, NavigableString):
            return normalize_whitespace(str(element))
        
        tag = element.name
        if tag in {'script', 'style'}:
            return ''

        if tag in {'br'}:
            return '\n'

        if tag in {'hr'}:
            return '\n---\n'

        if tag in {'h1', 'h2', 'h3', 'h4', 'h5', 'h6'}:
            level = int(tag[1])
            content = render_children(element)
            content = normalize_whitespace(content)
            if not content:
                return ''
            return f"\n\n{'#' * level} {content}\n\n"

        if tag in INLINE_TAGS:
            content = render_children(element)
            content = normalize_whitespace(content)
            if not content:
                return ''
            if tag in {'b', 'strong'}:
                return f'**{content}**'
            return f'*{content}*'

        if tag == 'ul':
            items = [process_element(child) for child in element.find_all('li', recursive=False)]
            items = [item for item in items if item]
            return '\n'.join(items) + ('\n' if items else '')

        if tag == 'ol':
            items = []
            for index, child in enumerate(element.find_all('li', recursive=False), start=1):
                item = process_element(child)
                if item:
                    item = re.sub(r'^-\s+', f'{index}. ', item.strip())
                    items.append(item)
            return '\n'.join(items) + ('\n' if items else '')

        if tag == 'li':
            nested_lists = ''.join(process_element(child) for child in element.find_all(['ul', 'ol'], recursive=False))
            inline_parts = []
            for child in element.contents:
                if getattr(child, 'name', None) in {'ul', 'ol'}:
                    continue
                piece = process_element(child)
                if piece:
                    inline_parts.append(piece)
            content = normalize_whitespace(''.join(inline_parts))
            bullet = f'- {content}' if content else '-'
            if nested_lists:
                return f'{bullet}\n{nested_lists.rstrip()}\n'
            return f'{bullet}\n'

        # Table Handling
        if tag == 'table':
            return f"\n\n{render_table(element)}\n\n"
        if tag == 'tr':
            return ''
        if tag in ['td', 'th']:
            return normalize_whitespace(render_children(element))

        if tag in {'p', 'div', 'section', 'article', 'header', 'footer', 'main', 'aside'}:
            content = render_children(element).strip()
            if not content:
                return ''
            return f'\n\n{content}\n\n'

        if tag in {'span', 'a', 'slot', 'button', 'lightning-primitive-icon', 'svg', 'g', 'path'}:
            return render_children(element)

        return render_children(element)

    def render_children(element):
        parts = []
        for child in element.children:
            piece = process_element(child)
            if piece:
                parts.append(piece)
        return ''.join(parts)

    def render_table(table_element):
        rows = []
        for row_element in table_element.find_all('tr', recursive=True):
            if row_element.find_parent('table') is not table_element:
                continue
            cells = [normalize_whitespace(render_children(cell)) for cell in row_element.find_all(['th', 'td'], recursive=False)]
            if not cells:
                continue
            rows.append(cells)

        if not rows:
            return ''

        header = rows[0]
        markdown_rows = [
            '| ' + ' | '.join(header) + ' |',
            '| ' + ' | '.join(['---'] * len(header)) + ' |',
        ]
        for row in rows[1:]:
            markdown_rows.append('| ' + ' | '.join(row) + ' |')
        return '\n'.join(markdown_rows)

    return re.sub(r'\n{3,}', '\n\n', process_element(soup)).strip()


def convert_html_file_to_markdown(input_path, output_path=None):
    input_path = Path(input_path)
    html_content = input_path.read_text(encoding='utf-8')
    markdown_content = html_to_markdown(html_content)

    if output_path is None:
        output_path = input_path.with_suffix('.md')
    else:
        output_path = Path(output_path)

    output_path.write_text(markdown_content, encoding='utf-8')
    return output_path

if __name__ == '__main__':
    source_file = Path(__file__).with_name('XLXS - GUIDE.html')
    destination_file = convert_html_file_to_markdown(source_file)
    print(f'Converted {source_file.name} -> {destination_file.name}')