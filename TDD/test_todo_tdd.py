import unittest
from todo_tdd import ToDoList

class ToDoListTests(unittest.TestCase):
    def setUp(self):
        self.todo = ToDoList()

    def test_add(self):
        i = self.todo.add_task("Comprar leite", "Leite desnatado")
        t = self.todo.get_task(i)
        self.assertEqual(t.name, "Comprar leite")
        self.assertEqual(t.description, "Leite desnatado")
        self.assertEqual(t.status, "pending")

    def test_add_empty(self):
        with self.assertRaises(ValueError):
            self.todo.add_task("", "x")

    def test_complete(self):
        i = self.todo.add_task("Estudar", "Cap 5")
        self.todo.mark_completed(i)
        self.assertEqual(self.todo.get_task(i).status, "completed")

    def test_complete_twice(self):
        i = self.todo.add_task("Correr", "5km")
        self.todo.mark_completed(i)
        with self.assertRaises(ValueError):
            self.todo.mark_completed(i)

    def test_in_progress(self):
        i = self.todo.add_task("Arrumar", "Sala")
        self.todo.mark_in_progress(i)
        self.assertEqual(self.todo.get_task(i).status, "in progress")

    def test_in_progress_after_completed(self):
        i = self.todo.add_task("Exercitar", "10min")
        self.todo.mark_completed(i)
        with self.assertRaises(ValueError):
            self.todo.mark_in_progress(i)

    def test_edit(self):
        i = self.todo.add_task("T1", "D1")
        self.todo.edit_task(i, "T2", "D2")
        t = self.todo.get_task(i)
        self.assertEqual(t.name, "T2")
        self.assertEqual(t.description, "D2")

    def test_edit_invalid(self):
        i = self.todo.add_task("T1", "D1")
        with self.assertRaises(ValueError):
            self.todo.edit_task(i, "", "D2")

    def test_edit_nonexistent(self):
        with self.assertRaises(KeyError):
            self.todo.edit_task(999, "T", "D")

    def test_delete(self):
        i = self.todo.add_task("Apagar", "D")
        self.todo.delete_task(i)
        with self.assertRaises(KeyError):
            self.todo.get_task(i)

    def test_delete_nonexistent(self):
        with self.assertRaises(KeyError):
            self.todo.delete_task(42)

if __name__ == "__main__":
    unittest.main()
