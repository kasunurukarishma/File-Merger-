import os
import sys
import glob
import pathlib
import datetime

def file_merger():

    print("\n================================")
    print("       FILE MERGER TOOL")
    print("================================")

    folder = input("Enter folder path: ")

    if not os.path.isdir(folder):
        print("Invalid folder path!")
        return

    files = glob.glob(os.path.join(folder, "*.txt"))

    if not files:
        print("No text files found!")
        return

    print("\nAvailable Text Files:")

    for i, file in enumerate(files, 1):
        print(i, ".", os.path.basename(file))

    print("\nEnter file numbers to merge.")
    print("Example: 1,2,3")

    try:
        choices = input("Enter your choice: ")
        numbers = [int(x.strip()) for x in choices.split(",")]

        selected_files = []

        for num in numbers:
            if num < 1 or num > len(files):
                print("Invalid file number!")
                return
            selected_files.append(files[num - 1])

        output_name = input("\nEnter output file name: ")

        if not output_name.endswith(".txt"):
            output_name += ".txt"

        output_path = pathlib.Path(folder) / output_name

        if any(os.path.abspath(f) == os.path.abspath(output_path)
               for f in selected_files):
            print("Output file cannot be one of the input files!")
            return

        with open(output_path, "w", encoding="utf-8") as output:

            for file in selected_files:
                with open(file, "r", encoding="utf-8") as input_file:
                    output.write(input_file.read())
                    output.write("\n\n")

        print("\n================================")
        print("       MERGING SUCCESSFUL")
        print("================================")
        print("Total Files Merged:", len(selected_files))
        print("Output File:", output_name)
        print("Date:", datetime.datetime.now().strftime("%d-%m-%Y"))
        print("File Location:", output_path)

    except ValueError:
        print("Please enter valid file numbers!")

    except Exception as e:
        print("Error:", e)


file_merger()