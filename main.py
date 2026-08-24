from todo_app.manager import TodoManager

MENU = """
===== TO-DO LIST =====
1. Lihat semua tugas
2. Tambah tugas
3. Tandai tugas selesai
4. Edit tugas
5. Hapus tugas
6. Keluar
"""


def print_tasks(tasks):
    if not tasks:
        print("Belum ada tugas.")
        return
    for task in tasks:
        status = "[x]" if task.done else "[ ]"
        print(f"{task.id}. {status} {task.title}")


def ask_task_id(prompt="Masukkan ID tugas: "):
    raw = input(prompt).strip()
    if not raw.isdigit():
        raise ValueError("ID harus berupa angka.")
    return int(raw)


def main():
    manager = TodoManager()

    while True:
        print(MENU)
        choice = input("Pilih menu: ").strip()

        try:
            if choice == "1":
                print_tasks(manager.list_tasks())
            elif choice == "2":
                title = input("Judul tugas: ")
                manager.add_task(title)
                print("Tugas berhasil ditambahkan.")
            elif choice == "3":
                task_id = ask_task_id()
                manager.complete_task(task_id)
                print("Tugas ditandai selesai.")
            elif choice == "4":
                task_id = ask_task_id()
                new_title = input("Judul baru: ")
                manager.edit_task(task_id, new_title)
                print("Tugas berhasil diperbarui.")
            elif choice == "5":
                task_id = ask_task_id()
                manager.delete_task(task_id)
                print("Tugas berhasil dihapus.")
            elif choice == "6":
                print("Sampai jumpa!")
                break
            else:
                print("Pilihan tidak valid.")
        except ValueError as e:
            print(f"Error: {e}")


if __name__ == "__main__":
    main()
