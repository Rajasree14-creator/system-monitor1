#include <unistd.h>
#include "../include/stats.h"

int main() {

    const char *logfile = "system_stats.log";

    while (1) {
        collect_and_log_stats(logfile);
        sleep(30);
    }

    return 0;
}
