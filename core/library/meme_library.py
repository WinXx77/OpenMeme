from pathlib import Path
import json

class MemeTemplate:

    def __init__(self, title: str, file_path: str, tags=None, thumbnail_path=None):
        self.title = title
        self.file_path = file_path
        self.tags = tags or []
        self.thumbnail_path = thumbnail_path

class MemeLibrary:

    def __init__(self, index_path: str):
        self.templates = {}
        self.load_index(index_path)

    def load_index(self, index_path: str):
        index_path = Path(index_path)
        if not index_path.exists():
            raise FileNotFoundError(f'Index file not found: {index_path}')
        with open(index_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
        for t in data:
            template = MemeTemplate(title=t['title'], file_path=t['path'], tags=t.get('tags', []), thumbnail_path=t.get('thumbnail'))
            self.templates[t['title'].lower()] = template

    def search_by_title(self, query: str):
        q = query.lower()
        results = []
        for template in self.templates.values():
            if q in template.title.lower():
                results.append({'title': template.title, 'file_path': template.file_path, 'thumbnail': template.thumbnail_path, 'tags': template.tags})
        return results

    def search_by_tag(self, tag: str):
        t = tag.lower()
        results = []
        for template in self.templates.values():
            if any((t == x.lower() for x in template.tags)):
                results.append({'title': template.title, 'file_path': template.file_path, 'thumbnail': template.thumbnail_path, 'tags': template.tags})
        return results

    def all_templates(self):
        return [{'title': t.title, 'file_path': t.file_path, 'thumbnail': t.thumbnail_path, 'tags': t.tags} for t in self.templates.values()]