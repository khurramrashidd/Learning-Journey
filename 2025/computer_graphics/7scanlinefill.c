#include <graphics.h>
#include <conio.h>
#include <stdio.h>

#define MAX 20

struct Edge {
    int y_max;
    float x_of_ymin;
    float inverse_slope;
};

void scanLineFill(int x[], int y[], int n) {
    struct Edge edgeTable[MAX];
    int i, j, k, y_min = 480, y_max = 0;
    int y_scan;

    k = 0;
    for (i = 0; i < n; i++) {
        int x1 = x[i];
        int y1 = y[i];
        int x2 = x[(i + 1) % n];
        int y2 = y[(i + 1) % n];

        if (y1 == y2)
            continue; // Skip horizontal edges

        edgeTable[k].inverse_slope = (float)(x2 - x1) / (y2 - y1);

        if (y1 < y2) {
            edgeTable[k].y_max = y2;
            edgeTable[k].x_of_ymin = x1;
            y_min = y1 < y_min ? y1 : y_min;
            y_max = y2 > y_max ? y2 : y_max;
        } else {
            edgeTable[k].y_max = y1;
            edgeTable[k].x_of_ymin = x2;
            y_min = y2 < y_min ? y2 : y_min;
            y_max = y1 > y_max ? y1 : y_max;
        }

        k++;
    }

    for (y_scan = y_min; y_scan <= y_max; y_scan++) {
        float intersect_x[MAX];
        int count = 0;

        for (i = 0; i < n; i++) {
            int y1 = y[i];
            int y2 = y[(i + 1) % n];
            int x1 = x[i];
            int x2 = x[(i + 1) % n];

            if (y1 == y2)
                continue;

            if ((y_scan >= y1 && y_scan < y2) || (y_scan >= y2 && y_scan < y1)) {
                float x_int = x1 + (float)(y_scan - y1) * (x2 - x1) / (y2 - y1);
                intersect_x[count++] = x_int;
            }
        }

        // Sort intersections
        for (i = 0; i < count - 1; i++) {
            for (j = 0; j < count - i - 1; j++) {
                if (intersect_x[j] > intersect_x[j + 1]) {
                    float temp = intersect_x[j];
                    intersect_x[j] = intersect_x[j + 1];
                    intersect_x[j + 1] = temp;
                }
            }
        }

        // Fill between pairs
        for (i = 0; i < count; i += 2) {
            line((int)intersect_x[i], y_scan, (int)intersect_x[i + 1], y_scan);
        }
    }
}

void main() {
    int gd = DETECT, gm;
    int poly_x[MAX], poly_y[MAX], n, i;

    initgraph(&gd, &gm, "C:\\Turboc3\\BGI");

    printf("Enter number of vertices of the polygon: ");
    scanf("%d", &n);

    printf("Enter coordinates (x y) of each vertex:\n");
    for (i = 0; i < n; i++) {
        printf("Vertex %d: ", i + 1);
        scanf("%d %d", &poly_x[i], &poly_y[i]);
    }

    // Draw polygon outline
    for (i = 0; i < n; i++) {
        line(poly_x[i], poly_y[i], poly_x[(i + 1) % n], poly_y[(i + 1) % n]);
    }

    getch();

    // Fill polygon
    scanLineFill(poly_x, poly_y, n);

    getch();
    closegraph();
}
