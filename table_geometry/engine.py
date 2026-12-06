from dataclasses import dataclass

@dataclass(frozen=True)
class Cell:
    id: str
    text: str
    x1: float
    y1: float
    x2: float
    y2: float

class TableGeometry:
    def __init__(self, cells, header_bottom, header_right):
        self.cells = list(cells)
        self.header_bottom = header_bottom
        self.header_right = header_right
        if len({c.id for c in self.cells}) != len(self.cells):
            raise ValueError('Duplicate IDs')
        for c in self.cells:
            if not (c.x1 < c.x2 and c.y1 < c.y2):
                raise ValueError(f'Invalid bounds: {c.id}')
        for i,a in enumerate(self.cells):
            for b in self.cells[i+1:]:
                if max(a.x1,b.x1)<min(a.x2,b.x2) and max(a.y1,b.y1)<min(a.y2,b.y2):
                    raise ValueError(f'Overlapping cells: {a.id}, {b.id}')

    def parents(self, cell, axis):
        if axis not in ('above','left'):
            raise ValueError(axis)
        if axis == 'above':
            candidates = [c for c in self.cells if c.y2 <= min(cell.y1,self.header_bottom) and c.x1 <= cell.x1 and c.x2 >= cell.x2]
            distance = lambda c: cell.y1-c.y2
        else:
            candidates = [c for c in self.cells if c.x2 <= min(cell.x1,self.header_right) and c.y1 <= cell.y1 and c.y2 >= cell.y2]
            distance = lambda c: cell.x1-c.x2
        return sorted(candidates,key=lambda c:(distance(c),c.id))

    def chain(self, cell, axis):
        result = []
        while candidates := self.parents(cell,axis):
            cell = candidates[0]
            result.append(cell)
        return list(reversed(result))

    def context(self, cell_id):
        cell = next(c for c in self.cells if c.id == cell_id)
        return {'cell_id':cell.id,'text':cell.text, 'column_context':[c.text for c in self.chain(cell,'above')], 'row_context':[c.text for c in self.chain(cell,'left')]}
