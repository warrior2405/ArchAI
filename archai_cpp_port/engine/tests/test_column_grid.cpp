// Mirrors tests/test_column_grid.py exactly, case for case — the
// whole point of this port is that both versions produce identical
// output, so the test suite itself should be identical, not just
// "equivalent."

#include <gtest/gtest.h>
#include "column_grid.hpp"

using namespace archai;

TEST(ColumnGrid, GoldenProjectProducesCleanGrid) {
    // Raju's 3BHK: 12m x 18m plot, Ahmedabad setbacks, G+1, Zone III
    ColumnGrid grid = generate_column_grid(12.0, 18.0, 3.0, 1.5, 1.5, 2, "III");
    EXPECT_DOUBLE_EQ(grid.buildable_w, 9.0);
    EXPECT_DOUBLE_EQ(grid.buildable_l, 13.5);
    EXPECT_EQ(grid.n_bays_x, 2);
    EXPECT_EQ(grid.n_bays_y, 3);
    EXPECT_DOUBLE_EQ(grid.span_x, 4.5);
    EXPECT_DOUBLE_EQ(grid.span_y, 4.5);
    EXPECT_EQ(grid.columns.size(), 12u);  // (2+1) x (3+1)
}

TEST(ColumnGrid, GoldenProjectColumnSizeG1MediumSoil) {
    ColumnGrid grid = generate_column_grid(12.0, 18.0, 3.0, 1.5, 1.5, 2, "III");
    EXPECT_EQ(grid.columns[0].width_mm, 230);
    EXPECT_EQ(grid.columns[0].depth_mm, 300);
}

TEST(ColumnGrid, GPlus2ZoneIIIUsesDuctileColumnSize) {
    ColumnGrid grid = generate_column_grid(12.0, 18.0, 3.0, 1.5, 1.5, 3, "III");
    EXPECT_EQ(grid.columns[0].width_mm, 300);
    EXPECT_EQ(grid.columns[0].depth_mm, 450);
}

TEST(ColumnGrid, EverySpanWithinIS456Limits) {
    struct PlotSize { double w, l; };
    std::vector<PlotSize> plots = {{8, 10}, {12, 18}, {30, 40}, {9, 9}, {15, 60}};
    for (const auto& p : plots) {
        ColumnGrid grid = generate_column_grid(p.w, p.l, 3.0, 1.5, 1.5, 2, "III");
        EXPECT_GE(grid.span_x, 3.0 - 1e-9) << "span_x for " << p.w << "x" << p.l;
        EXPECT_LE(grid.span_x, 6.0 + 1e-9) << "span_x for " << p.w << "x" << p.l;
        EXPECT_GE(grid.span_y, 3.0 - 1e-9) << "span_y for " << p.w << "x" << p.l;
        EXPECT_LE(grid.span_y, 6.0 + 1e-9) << "span_y for " << p.w << "x" << p.l;
    }
}

TEST(ColumnGrid, PlotTooSmallForSetbacksThrows) {
    EXPECT_THROW(
        generate_column_grid(2.0, 3.0, 3.0, 1.5, 1.5, 2, "III"),
        std::invalid_argument
    );
}

TEST(ColumnGrid, ColumnsPositionedFromSetbackOriginNotPlotEdge) {
    ColumnGrid grid = generate_column_grid(12.0, 18.0, 3.0, 1.5, 1.5, 2, "III");
    double min_x = grid.columns[0].x, min_y = grid.columns[0].y;
    for (const auto& c : grid.columns) {
        min_x = std::min(min_x, c.x);
        min_y = std::min(min_y, c.y);
    }
    EXPECT_DOUBLE_EQ(min_x, 1.5);  // side_setback_m
    EXPECT_DOUBLE_EQ(min_y, 1.5);  // rear_setback_m
}

// --- Cross-language agreement: Python's round() vs C++'s round() ---

TEST(PythonRound, MatchesPythonBankersRoundingOnTies) {
    // Python: round(2.5) == 2, round(3.5) == 4, round(0.5) == 0,
    // round(1.5) == 2 -- round HALF TO EVEN, not away from zero.
    // std::round(2.5) in C++ would give 3, which would silently
    // disagree with column_grid.py on any plot dimension that
    // happens to produce an exact .5 bay-count ratio.
    EXPECT_EQ(python_round(2.5), 2);
    EXPECT_EQ(python_round(3.5), 4);
    EXPECT_EQ(python_round(0.5), 0);
    EXPECT_EQ(python_round(1.5), 2);
}

TEST(PythonRound, MatchesPythonOnNonTieValues) {
    EXPECT_EQ(python_round(2.4), 2);
    EXPECT_EQ(python_round(2.6), 3);
    EXPECT_EQ(python_round(2.0), 2);
}

int main(int argc, char** argv) {
    ::testing::InitGoogleTest(&argc, argv);
    return RUN_ALL_TESTS();
}
