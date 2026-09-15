cmake_minimum_required(VERSION 3.16)
project(archai_engine CXX)

set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)

if(NOT CMAKE_BUILD_TYPE)
    set(CMAKE_BUILD_TYPE Release)
endif()

find_package(nlohmann_json 3.2.0 REQUIRED)

include_directories(include)

add_library(archai_core
    src/column_grid.cpp
    src/room_layout.cpp
    src/foundation.cpp
    src/slab_beam.cpp
)
target_link_libraries(archai_core PUBLIC nlohmann_json::nlohmann_json)

add_executable(archai_engine src/main.cpp)
target_link_libraries(archai_engine PRIVATE archai_core)

# Cross-validation utility — see tools/print_room_layout.cpp's own
# header comment for why this exists as a separate small binary.
add_executable(print_room_layout tools/print_room_layout.cpp)
target_link_libraries(print_room_layout PRIVATE archai_core)

# Tests — built only if this is the top-level project (so embedding
# this as a subdirectory elsewhere doesn't drag in test deps), and
# only if GoogleTest is actually available, so a plain `cmake ..` on
# a machine without it still configures the engine itself successfully.
if(CMAKE_SOURCE_DIR STREQUAL CMAKE_CURRENT_SOURCE_DIR)
    find_package(GTest QUIET)
    if(GTest_FOUND)
        enable_testing()
        add_executable(archai_tests
            tests/test_column_grid.cpp
            tests/test_room_layout.cpp
            tests/test_foundation.cpp
            tests/test_slab_beam.cpp
        )
        target_link_libraries(archai_tests PRIVATE archai_core GTest::gtest GTest::gtest_main)
        add_test(NAME archai_tests COMMAND archai_tests)
    else()
        message(STATUS "GoogleTest not found — skipping archai_tests target. "
                        "Install libgtest-dev to build tests.")
    endif()
endif()
