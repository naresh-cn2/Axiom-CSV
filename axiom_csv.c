#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <fcntl.h>
#include <sys/mman.h>
#include <sys/stat.h>
#include <unistd.h>

// This is the function Python will call
double calculate_success_total(const char* filepath) {
    int fd = open(filepath, O_RDONLY);
    if (fd == -1) return -1.0;

    struct stat sb;
    if (fstat(fd, &sb) == -1) {
        close(fd);
        return -1.0;
    }

    // Map the file directly into memory
    char* mapped_data = mmap(NULL, sb.st_size, PROT_READ, MAP_PRIVATE, fd, 0);
    if (mapped_data == MAP_FAILED) {
        close(fd);
        return -1.0;
    }

    double total = 0.0;
    char* ptr = mapped_data;
    char* end = mapped_data + sb.st_size;

    // 1. Skip the header row
    while (ptr < end && *ptr != '\n') ptr++;
    if (ptr < end) ptr++; 

    // 2. Scan the file byte-by-byte
    while (ptr < end) {
        int comma_count = 0;
        char* amount_str = NULL;
        char* status_str = NULL;

        // Read the line until we hit a newline \n
        while (ptr < end && *ptr != '\n') {
            if (*ptr == ',') {
                comma_count++;
                if (comma_count == 2) {
                    amount_str = ptr + 1; // The start of the Amount column
                } else if (comma_count == 3) {
                    status_str = ptr + 1; // The start of the Status column
                }
            }
            ptr++;
        }

        // 3. If the status is SUCCESS, convert the amount and add it
        if (status_str != NULL && (ptr - status_str >= 7)) {
            if (strncmp(status_str, "SUCCESS", 7) == 0) {
                total += strtod(amount_str, NULL);
            }
        }

        // Move past the newline to the next row
        if (ptr < end) ptr++;
    }

    // Cleanup memory map
    munmap(mapped_data, sb.st_size);
    close(fd);

    return total;
}
