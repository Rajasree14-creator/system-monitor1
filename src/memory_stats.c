#include <stdio.h>
#include "../include/stats.h"

static double calculate_memory_usage(long total, long free) {
    if (total == 0) return 0;
    return ((double)(total - free) / total) * 100.0;
}

double get_memory_usage() {
    FILE *fp = fopen("/proc/meminfo", "r");
    if (!fp) return -1;

    long total, free;

    fscanf(fp, "MemTotal: %ld kB\n", &total);
    fscanf(fp, "MemFree: %ld kB\n", &free);

    fclose(fp);

    return calculate_memory_usage(total, free);
}
