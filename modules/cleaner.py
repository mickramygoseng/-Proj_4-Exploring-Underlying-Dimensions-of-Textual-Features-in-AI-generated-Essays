import re
import html as _html


class Clean:
    def clean(text, keep_paragraphs = False, keep_csv_linebreaks = False):
        
        PARAGRAPH_PLACEHOLDER = "||PARA||"

        if keep_csv_linebreaks:
            text = text.replace('\\n\\n', PARAGRAPH_PLACEHOLDER)
            text = text.replace('\\n', PARAGRAPH_PLACEHOLDER)
            text = re.sub(r'\n{2,}', PARAGRAPH_PLACEHOLDER, text)
            text = re.sub(r'(?<=[.!?])\s{2,}(?=[A-Z])', PARAGRAPH_PLACEHOLDER, text)

        try:
            text = text.encode('latin-1').decode('utf-8')
        except (UnicodeDecodeError, UnicodeEncodeError):
            pass  
    
        text = text.replace('\\n\\n', '\n\n').replace('\\n', '\n')
        text = text.replace('\\t', ' ')
        text = re.sub(r'<!--.*?-->', ' ', text, flags=re.DOTALL)
        text = re.sub(r'<[^>]+>', ' ', text)
        text = _html.unescape(text)
        text = re.sub(r'&#?[a-zA-Z0-9]+;', '', text)
        text = re.sub(r'\x1b\[[0-9;]*[mGKHF]', '', text)
        text = re.sub(r'`{3}.*?`{3}', ' ', text, flags=re.DOTALL)
        text = re.sub(r'^#{1,6}\s+', '', text, flags=re.MULTILINE)
        text = re.sub(r'^\s*[-*_]{3,}\s*$', '', text, flags=re.MULTILINE)
        text = re.sub(r'\*{3}(.+?)\*{3}', r'\1', text, flags=re.DOTALL)
        text = re.sub(r'\*{2}(.+?)\*{2}', r'\1', text, flags=re.DOTALL)
        text = re.sub(r'\*(.+?)\*',r'\1', text, flags=re.DOTALL)
        text = re.sub(r'_{2}(.+?)_{2}',r'\1', text, flags=re.DOTALL)
        text = re.sub(r'_(.+?)_',r'\1', text, flags=re.DOTALL)
        text = re.sub(r'~~(.+?)~~',r'\1', text, flags=re.DOTALL)
        text = re.sub(r'`(.+?)`',r'\1', text)
        text = re.sub(r'^\s*>\s?', '', text, flags=re.MULTILINE)
        text = re.sub(r'!\[([^\]]*)\]\([^)]*\)', r'\1', text)
        text = re.sub(r'\[([^\]]+)\]\([^)]*\)',r'\1', text)
        text = re.sub(r'<(https?://[^>]+)>',r'\1', text)
        text = re.sub(r'^\s*[-*+]\s+', '', text, flags=re.MULTILINE)
        text = re.sub(r'^\s*\d+\.\s+', '', text, flags=re.MULTILINE)
        text = re.sub(r'[ \t]+$', '', text, flags=re.MULTILINE)
    
        if keep_paragraphs:
            text = re.sub(r'(?<!\n)\n(?!\n)', ' ', text)
            text = re.sub(r'\n{3,}', '\n\n', text)
            paragraphs = [p.strip() for p in text.split('\n\n')]
            paragraphs = [p for p in paragraphs if p]
            text = '\n\n'.join(paragraphs)
        else:
            text = text.replace('\n', ' ')
    
        text = re.sub(r' {2,}', ' ', text)
        text = text.strip()

        # Restore all preserved paragraph breaks
        if keep_csv_linebreaks:
            text = re.sub(r'\s*' + re.escape(PARAGRAPH_PLACEHOLDER) + r'\s*', '\n\n', text)
            text = text.strip()
    
        return text