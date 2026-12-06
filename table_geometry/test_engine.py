import unittest
from engine import Cell, TableGeometry

class Tests(unittest.TestCase):
    def setUp(self):
        self.table = TableGeometry([
            Cell('a','№',0,0,1,2), Cell('b','Товар',1,0,3,2),
            Cell('c','Технические характеристики',3,0,7,1),
            Cell('d','Мощность',3,1,5,2), Cell('e','Габариты',5,1,7,2),
            Cell('f','1',0,2,1,5), Cell('g','Холодильник',1,2,3,5),
            Cell('h','150 Вт',3,2,5,5), Cell('i','Высота 180 см',5,2,7,3),
            Cell('j','Ширина 60 см',5,3,7,4), Cell('k','Глубина 65 см',5,4,7,5),
            Cell('l','2',0,5,1,6), Cell('m','Морозильник',1,5,3,6),
            Cell('n','200 Вт',3,5,5,6), Cell('o','Высота 90 см',5,5,7,6)
        ],2,3)
    def test_power(self):
        self.assertEqual(self.table.context('h')['column_context'],['Технические характеристики','Мощность'])
    def test_split(self):
        for id in ('i','j','k'):
            self.assertEqual(self.table.context(id)['column_context'],['Технические характеристики','Габариты'])
            self.assertEqual(self.table.context(id)['row_context'],['1','Холодильник'])
    def test_second_product(self):
        self.assertEqual(self.table.context('n')['row_context'],['2','Морозильник'])
        self.assertEqual(self.table.context('n')['column_context'],['Технические характеристики','Мощность'])
    def test_deep(self):
        t=TableGeometry([Cell(str(i),str(i),0,i,1,i+1) for i in range(21)],20,0)
        self.assertEqual(len(t.context('20')['column_context']),20)
    def test_overlap(self):
        with self.assertRaises(ValueError):
            TableGeometry([Cell('a','a',0,0,2,2),Cell('b','b',1,1,3,3)],1,1)

if __name__=='__main__': unittest.main()
