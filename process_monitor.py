"""
Process Monitor
---------------
File: process_monitor.py

Features
--------
✔ List Running Processes
✔ Process Information
✔ CPU Usage
✔ Memory Usage
✔ High CPU Detection
✔ High Memory Detection
✔ Process Search
✔ Summary Report

Requires:
pip install psutil
"""

import psutil


class ProcessMonitor:

    def __init__(self):

        self.processes = []

    # ----------------------------------
    # Refresh Process List
    # ----------------------------------
    def refresh(self):

        self.processes = []

        for process in psutil.process_iter(

                ['pid',
                 'name',
                 'cpu_percent',
                 'memory_percent']):

            try:

                self.processes.append({

                    "PID":
                        process.info["pid"],

                    "Name":
                        process.info["name"],

                    "CPU":
                        round(
                            process.info["cpu_percent"],
                            2
                        ),

                    "Memory":
                        round(
                            process.info["memory_percent"],
                            2
                        )

                })

            except (

                psutil.NoSuchProcess,
                psutil.AccessDenied,
                psutil.ZombieProcess

            ):

                continue

    # ----------------------------------
    # Total Processes
    # ----------------------------------
    def total_processes(self):

        return len(self.processes)

    # ----------------------------------
    # High CPU Processes
    # ----------------------------------
    def high_cpu(self,
                 threshold=20):

        return [

            process

            for process in self.processes

            if process["CPU"] >= threshold

        ]

    # ----------------------------------
    # High Memory Processes
    # ----------------------------------
    def high_memory(self,
                    threshold=5):

        return [

            process

            for process in self.processes

            if process["Memory"] >= threshold

        ]

    # ----------------------------------
    # Search Process
    # ----------------------------------
    def search(self,
               keyword):

        keyword = keyword.lower()

        return [

            process

            for process in self.processes

            if keyword in
            process["Name"].lower()

        ]

    # ----------------------------------
    # Summary
    # ----------------------------------
    def summary(self):

        return {

            "Running Processes":
                self.total_processes(),

            "High CPU":
                len(
                    self.high_cpu()
                ),

            "High Memory":
                len(
                    self.high_memory()
                )

        }

    # ----------------------------------
    # Display One Process
    # ----------------------------------
    def display_process(self,
                        process):

        print()

        for key, value in process.items():

            print(f"{key:<10}: {value}")

    # ----------------------------------
    # Display All Processes
    # ----------------------------------
    def display_processes(self):

        if not self.processes:

            print("\nNo process information.")

            return

        print("\n========== PROCESS LIST ==========\n")

        for process in self.processes:

            print(

                f'{process["PID"]:<8}'
                f'{process["Name"]:<30}'
                f'CPU:{process["CPU"]:<8}'
                f'MEM:{process["Memory"]}'

            )

    # ----------------------------------
    # Display Summary
    # ----------------------------------
    def display_summary(self):

        report = self.summary()

        print("\n========== SUMMARY ==========\n")

        for key, value in report.items():

            print(f"{key:<20}: {value}")


# ----------------------------------
# Example
# ----------------------------------

if __name__ == "__main__":

    monitor = ProcessMonitor()

    while True:

        print("\n1. Refresh Process List")
        print("2. View Processes")
        print("3. Search Process")
        print("4. High CPU Processes")
        print("5. High Memory Processes")
        print("6. Summary")
        print("7. Exit")

        choice = input("\nEnter Choice: ")

        if choice == "1":

            monitor.refresh()

            print("\nProcess list updated.")

        elif choice == "2":

            monitor.display_processes()

        elif choice == "3":

            name = input(
                "Process Name: "
            )

            results = monitor.search(
                name
            )

            if results:

                for process in results:

                    monitor.display_process(
                        process
                    )

            else:

                print("\nProcess not found.")

        elif choice == "4":

            processes = monitor.high_cpu()

            if not processes:

                print("\nNo high CPU processes.")

            else:

                for process in processes:

                    monitor.display_process(
                        process
                    )

        elif choice == "5":

            processes = monitor.high_memory()

            if not processes:

                print("\nNo high memory processes.")

            else:

                for process in processes:

                    monitor.display_process(
                        process
                    )

        elif choice == "6":

            monitor.display_summary()

        elif choice == "7":

            print(
                "\nThank you for using Process Monitor."
            )

            break

        else:

            print("\nInvalid choice.")