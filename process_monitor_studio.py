"""
Process Monitor Studio
----------------------
Main file for Process Monitor.
"""

from process_monitor import ProcessMonitor


class ProcessMonitorStudio:

    def __init__(self):

        self.monitor = ProcessMonitor()

    # ----------------------------------
    # Refresh
    # ----------------------------------
    def refresh(self):

        self.monitor.refresh()

        print("\nProcess list refreshed successfully.")

    # ----------------------------------
    # View All Processes
    # ----------------------------------
    def view_processes(self):

        self.monitor.display_processes()

    # ----------------------------------
    # Search Process
    # ----------------------------------
    def search_process(self):

        keyword = input(
            "\nEnter Process Name: "
        ).strip()

        results = self.monitor.search(
            keyword
        )

        if not results:

            print("\nNo matching process found.")

            return

        print("\n========== SEARCH RESULT ==========\n")

        for process in results:

            self.monitor.display_process(
                process)

    # ----------------------------------
    # High CPU
    # ----------------------------------
    def high_cpu(self):

        processes = self.monitor.high_cpu()

        if not processes:

            print("\nNo high CPU processes.")

            return

        print("\n========== HIGH CPU ==========\n")

        for process in processes:

            self.monitor.display_process(
                process
            )

    # ----------------------------------
    # High Memory
    # ----------------------------------
    def high_memory(self):

        processes = self.monitor.high_memory()

        if not processes:

            print("\nNo high memory processes.")

            return

        print("\n========== HIGH MEMORY ==========\n")

        for process in processes:

            self.monitor.display_process(
                process
            )

    # ----------------------------------
    # Summary
    # ----------------------------------
    def summary(self):

        self.monitor.display_summary()

    # ----------------------------------
    # Menu
    # ----------------------------------
    def menu(self):

        while True:

            print("\n" + "=" * 55)
            print("             PROCESS MONITOR")
            print("=" * 55)
            print("1. Refresh Process List")
            print("2. View All Processes")
            print("3. Search Process")
            print("4. High CPU Processes")
            print("5. High Memory Processes")
            print("6. Summary")
            print("7. Exit")

            choice = input(
                "\nEnter Choice: "
            ).strip()

            if choice == "1":

                self.refresh()

            elif choice == "2":

                self.view_processes()

            elif choice == "3":

                self.search_process()

            elif choice == "4":

                self.high_cpu()

            elif choice == "5":

                self.high_memory()

            elif choice == "6":

                self.summary()

            elif choice == "7":

                print(
                    "\nThank you for using Process Monitor."
                )

                break

            else:

                print("\nInvalid choice.")


# ----------------------------------
# Main
# ----------------------------------

if __name__ == "__main__":

    studio = ProcessMonitorStudio()

    studio.menu()