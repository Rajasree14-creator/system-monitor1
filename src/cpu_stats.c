#include <stdio.h>
#include <stdlib.h>
#include "../include/stats.h"

static double read_cpu_stat() {
    FILE *fp = fopen("/proc/stat", "r");
    if (!fp) return -1;

    long user, nice, system, idle;
    fscanf(fp, "cpu %ld %ld %ld %ld", &user, &nice, &system, &idle);
    fclose(fp);

    long total = user + nice + system + idle;
    if (total == 0) return 0;

    return ((double)(user + system) / total) * 100.0;
}

double get_cpu_usage() {
    return read_cpu_stat();
}
