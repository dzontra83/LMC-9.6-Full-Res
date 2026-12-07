// Host-only wrapper around Rawr (GPL-3.0) quad stages, for A/B measurement.
#include "QuadGainField.h"
#include "QuadDisparity.h"
#include "QuadConvert.h"
#include <chrono>
using namespace rawrcam::imaging;
extern "C" {
double rw_noise(const uint16_t* raw, int w, int h, float black, float white, float* slope, float* floor_, float* dev, int* active) {
    auto t = std::chrono::steady_clock::now();
    QuadGainField g = fitQuadGainField(raw, w, h, black, white, 8);
    *slope = g.noiseSlope; *floor_ = g.noiseFloor; *dev = g.deviation; *active = g.active;
    return std::chrono::duration<double, std::milli>(std::chrono::steady_clock::now() - t).count();
}
double rw_disp(uint16_t* raw, int w, int h, float black, float slope, float floor_, int threads) {
    auto t = std::chrono::steady_clock::now();
    correctQuadDisparity(raw, w, h, 0, black, slope, floor_, threads);
    return std::chrono::duration<double, std::milli>(std::chrono::steady_clock::now() - t).count();
}
double rw_conv(const uint16_t* quad, const uint16_t* det, uint16_t* out, int w, int h, float black, int threads) {
    auto t = std::chrono::steady_clock::now();
    quadConvert(quad, det, out, w, h, 0, black, threads);
    return std::chrono::duration<double, std::milli>(std::chrono::steady_clock::now() - t).count();
}
}
