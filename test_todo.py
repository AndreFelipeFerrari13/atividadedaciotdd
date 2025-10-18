import unittest
from todo import ToDoList

class TestToDoListTDD(unittest.TestCase):
    def setUp(self):
        self.todo = ToDoList()

    def test_TEST_01_add_task_success(self):
        task_id = self.todo.add_task("Estudar TDD", "Ler o capítulo introdutório")
        task = self.todo.get_task(task_id)
        self.assertIsInstance(task_id, int)
        self.assertEqual(task.name, "Estudar TDD")
        self.assertEqual(task.description, "Ler o capítulo introdutório")
        self.assertEqual(task.status, "pendente")

    def test_TEST_02_add_task_without_name_raises(self):
        with self.assertRaises(ValueError):
            self.todo.add_task("", "Descrição")

    def test_TEST_03_mark_completed_updates_status(self):
        task_id = self.todo.add_task("Pagar contas", "Luz e água")
        changed = self.todo.mark_completed(task_id)
        task = self.todo.get_task(task_id)
        self.assertTrue(changed)
        self.assertEqual(task.status, "concluída")

    def test_TEST_04_cannot_mark_completed_twice(self):
        task_id = self.todo.add_task("Enviar email", "Responder cliente")
        first = self.todo.mark_completed(task_id)
        second = self.todo.mark_completed(task_id)
        task = self.todo.get_task(task_id)
        self.assertTrue(first)
        self.assertFalse(second)
        self.assertEqual(task.status, "concluída")

    def test_TEST_05_mark_in_progress(self):
        task_id = self.todo.add_task("Fazer compras", "Frutas e legumes")
        changed = self.todo.mark_in_progress(task_id)
        task = self.todo.get_task(task_id)
        self.assertTrue(changed)
        self.assertEqual(task.status, "em andamento")

    def test_TEST_06_cannot_mark_in_progress_if_already_completed(self):
        task_id = self.todo.add_task("Fechar relatório", "Capítulo final")
        self.todo.mark_completed(task_id)
        with self.assertRaises(ValueError):
            self.todo.mark_in_progress(task_id)
        task = self.todo.get_task(task_id)
        self.assertEqual(task.status, "concluída")

    def test_TEST_07_edit_task_name_and_description(self):
        task_id = self.todo.add_task("Nome antigo", "Desc antiga")
        updated = self.todo.edit_task(task_id, name="Nome novo", description="Desc nova")
        self.assertEqual(updated.name, "Nome novo")
        self.assertEqual(updated.description, "Desc nova")
        self.assertEqual(updated.status, "pendente")

    def test_TEST_08_edit_nonexistent_task_raises(self):
        with self.assertRaises(KeyError):
            self.todo.edit_task(999, name="X")

    def test_TEST_09_delete_task_success(self):
        task_id = self.todo.add_task("Tarefa temporária", "Será removida")
        ok = self.todo.delete_task(task_id)
        self.assertTrue(ok)
        with self.assertRaises(KeyError):
            self.todo.get_task(task_id)

    def test_TEST_10_delete_nonexistent_task_raises(self):
        with self.assertRaises(KeyError):
            self.todo.delete_task(404)

if __name__ == "__main__":
    unittest.main(verbosity=2)
