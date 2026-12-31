# Linux Commands Cheat Sheet

## 1. File & Directory Navigation
- `pwd` : Print current working directory path
- `ls -la` : List all files and folders (including hidden files)
- `cd <folder>` : Move into a folder (`cd ..` goes back one level)
- `mkdir <name>` : Create a new directory
- `touch <file>` : Create a new empty file
- `cp <src> <dest>` : Copy a file or folder (`cp -r` for folders)
- `mv <old> <new>` : Move or rename a file/folder
- `rm <file>` : Delete a file (`rm -rf <folder>` deletes a folder)
- `cat <file>` : Display file contents in the terminal

## 2. Searching Text (`grep`)
- `grep "word" file.txt` : Find lines containing "word" in a file
- `grep -i "word" file.txt` : Case-insensitive search
- `grep -r "word" .` : Recursively search inside all files in the current folder

## 3. Process Management
- `ps aux` : View all running processes and their Process IDs (PID)
- `top` : Monitor live CPU and memory usage (press `q` to quit)
- `kill <PID>` : Terminate a running process by its PID

## 4. File Permissions (`chmod`)
- `ls -l` : View file permissions (`r` = read, `w` = write, `x` = execute)
- `chmod +x script.sh` : Make a script executable
- `chmod 755 script.sh` : Give owner full access (7) and group/others read + execute (5)

## 5. Remote Connection (`ssh`)
- `ssh user@host` : Connect securely to a remote server
- `ssh-keygen` : Generate an SSH public/private key pair for authentication
