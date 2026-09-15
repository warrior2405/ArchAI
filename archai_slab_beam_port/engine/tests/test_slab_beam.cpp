// Mirrors tests/test_slab_beam.py exactly, case for case.

#include <gtest/gtest.h>
#include "slab_beam.hpp"

using namespace archai;

TEST(SlabBeam, OneWaySimplySupportedMatchesTableExactly) {
    SlabSpec s = size_slab(4.5, 10.0, "simply_supported");
    EXPECT_EQ(s.slab_type, "one_way");
    EXPECT_EQ(s.thickness_mm, 225);
}

TEST(SlabBeam, OneWayContinuousMatchesTableExactly) {
    SlabSpec s = size_slab(4.5, 10.0, "continuous");
    EXPECT_EQ(s.slab_type, "one_way");
    EXPECT_EQ(s.thickness_mm, 175);
}

TEST(SlabBeam, TwoWayContinuousUsesConsistentRoundingNotTablesInconsistentValue) {
    SlabSpec s = size_slab(4.5, 4.5, "continuous");
    EXPECT_EQ(s.slab_type, "two_way");
    EXPECT_EQ(s.thickness_mm, 145);  // not the table's inconsistent 150mm
}

TEST(SlabBeam, SlabTypeDeterminedBySpanRatio) {
    SlabSpec one_way = size_slab(3.0, 7.0, "continuous");
    SlabSpec two_way = size_slab(4.0, 5.0, "continuous");
    EXPECT_EQ(one_way.slab_type, "one_way");
    EXPECT_EQ(two_way.slab_type, "two_way");
}

TEST(SlabBeam, MinimumThicknessNeverViolated) {
    SlabSpec s = size_slab(1.0, 1.0, "continuous");
    EXPECT_GE(s.thickness_mm, 120);
}

TEST(SlabBeam, RoofSlabThickerThanEquivalentFloorSlab) {
    SlabSpec floor = size_slab(4.5, 4.5, "continuous", false);
    SlabSpec roof = size_slab(4.5, 4.5, "continuous", true);
    EXPECT_GT(roof.thickness_mm, floor.thickness_mm);
}

TEST(SlabBeam, MainBeamGoldenProjectSpan) {
    BeamSpec b = size_beam(4.5, 150, "main");
    EXPECT_EQ(b.depth_mm, 375);  // L/12
    EXPECT_GE(b.width_mm, 200);
}

TEST(SlabBeam, DuctileOverlayAppliesInSeismicZoneIIIPlus) {
    BeamSpec non_seismic = size_beam(2.0, 120, "main");
    BeamSpec seismic = size_beam(2.0, 120, "main", std::string("III"));
    EXPECT_TRUE(seismic.ductile_applied);
    EXPECT_FALSE(non_seismic.ductile_applied);
    EXPECT_GE(seismic.depth_mm, 300);
    EXPECT_GE(seismic.width_mm, 200);
}

TEST(SlabBeam, DuctileOverlayNotAppliedBelowZoneIII) {
    BeamSpec b = size_beam(2.0, 120, "main", std::string("II"));
    EXPECT_FALSE(b.ductile_applied);
}

TEST(SlabBeam, CantileverBeamShallowerDivisorThanMain) {
    BeamSpec main = size_beam(3.0, 150, "main");
    BeamSpec cantilever = size_beam(3.0, 150, "cantilever");
    EXPECT_GT(cantilever.depth_mm, main.depth_mm);
}

TEST(SlabBeam, LintelSizing) {
    BeamSpec lin = size_lintel(1.2, 230);
    EXPECT_EQ(lin.beam_type, "lintel");
    EXPECT_EQ(lin.width_mm, 230);
    EXPECT_GT(lin.depth_mm, 0);
}
