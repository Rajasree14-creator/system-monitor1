#include <stdio.h>
#include "../include/stats.h"

static double read_loadavg_value() {
    FILE *fp = fopen("/proc/loadavg", "r");
    if (!fp) return -1;

    double load;
    fscanf(fp, "%lf", &load);
    fclose(fp);

    return load;
}

double get_load_average() {
    return read_loadavg_value();
}
