#!/usr/bin/env python3
"""
Test FSIV common code functions in Python.
Equivalente a test_common_code.cpp
"""

import sys
import argparse
import cv2
import numpy as np

import common_code


from solutions_ref import (my_fsiv_canny_edge_detector,
                           my_fsiv_compute_edge_detector_confusion_matrix,
                           my_fsiv_compute_gradient_histogram,
                           my_fsiv_compute_histogram_percentile,
                           my_fsiv_histogram_idx_to_value,
                           my_fsiv_thinning_edge_map,
                           my_fsiv_percentile_edge_detector,
                           my_fsiv_otsu_edge_detector,
                           my_fsiv_canny_edge_detector,
                           my_fsiv_compute_ground_truth_image,
                           my_fsiv_compute_gradient_magnitude,
                           my_fsiv_compute_derivate,
                           my_fsiv_compute_F1_score,
                           my_fsiv_compute_precision,
                           my_fsiv_compute_sensitivity)


available_tests = (
    "fsiv_compute_derivate\n"
    "fsiv_compute_gradient_magnitude\n"
    "fsiv_compute_gradient_histogram\n"
    "fsiv_compute_histogram_percentile\n"
    "fsiv_histogram_idx_to_value\n"
    "fsiv_thinning_edge_map\n"
    "fsiv_percentile_edge_detector\n"
    "fsiv_otsu_edge_detector\n"
    "fsiv_canny_edge_detector\n"
    "fsiv_compute_ground_truth_image\n"
    "fsiv_compute_edge_detector_confusion_matrix\n"
    "fsiv_compute_sensitivity\n"
    "fsiv_compute_precision\n"
    "fsiv_compute_F1_score\n"
    "ALL\n"
)


def main():
    parser = argparse.ArgumentParser(
        description="Test FSIV common code functions.", add_help=False)
    parser.add_argument("-h", "--help", "-?", "--usage", action="help", default=argparse.SUPPRESS,
                        help="print this message")
    parser.add_argument("-r", "--rseed", type=int, default=None,
                        help="Set the random seed.")
    parser.add_argument("-l", "--list", action="store_true",
                        help="List of available tests.")
    parser.add_argument("test", nargs="?", default="ALL",
                        help="test to execute.")

    args = parser.parse_args()

    if args.list:
        print("Available tests: ")
        print(available_tests, end="")
        return 0

    seed = args.rseed if args.rseed is not None else int(
        cv2.getTickCount()) & 0xFFFFFFFF
    sys.stderr.write(f"Random seed: {seed}\n")
    np.random.seed(seed)

    test_to_execute = args.test
    tests = 0
    tests_passed = 0

    try:
        if test_to_execute in ("ALL", "fsiv_compute_derivate"):
            tests += 1
            subtests = 0
            subtests_passed = 0
            print("Testing fsiv_compute_derivate ... ")

            try:
                subtests += 1
                center = (int(np.random.randint(118, 138)),
                          int(np.random.randint(118, 138)))
                img = np.zeros((256, 256), dtype=np.uint8)
                cv2.circle(img, center, 64, 255, cv2.FILLED)
                print("\tfsiv_compute_derivate (s_ap=3, r_g=0) ... ",
                      end="", flush=True)
                my_dx, my_dy = my_fsiv_compute_derivate(img, 0, 3)
                your_dx, your_dy = common_code.fsiv_compute_derivate(img, 0, 3)
                norm_dx = cv2.norm(my_dx, your_dx)
                norm_dy = cv2.norm(my_dy, your_dy)
                if norm_dx < 1e-6 and norm_dy < 1e-6:
                    subtests_passed += 1
                    print(" Ok!")
                else:
                    print(f" Test fail: norm_dx={norm_dx}, norm_dy={norm_dy}")
            except Exception as e:
                print(f"Error: {e}")

            try:
                subtests += 1
                center = (int(np.random.randint(118, 138)),
                          int(np.random.randint(118, 138)))
                img = np.zeros((256, 256), dtype=np.uint8)
                cv2.circle(img, center, 64, 255, cv2.FILLED)
                print("\tfsiv_compute_derivate (s_ap=1, r_g=2) ... ",
                      end="", flush=True)
                my_dx, my_dy = my_fsiv_compute_derivate(img, 2, 1)
                your_dx, your_dy = common_code.fsiv_compute_derivate(img, 2, 1)
                norm_dx = cv2.norm(my_dx, your_dx)
                norm_dy = cv2.norm(my_dy, your_dy)
                if norm_dx < 1e-6 and norm_dy < 1e-6:
                    subtests_passed += 1
                    print(" Ok!")
                else:
                    print(f" Test fail: norm_dx={norm_dx}, norm_dy={norm_dy}")
            except Exception as e:
                print(f"Error: {e}")

            if subtests == subtests_passed:
                tests_passed += 1

        if test_to_execute in ("ALL", "fsiv_compute_gradient_magnitude"):
            tests += 1
            try:
                center = (int(np.random.randint(118, 138)),
                          int(np.random.randint(118, 138)))
                img = np.zeros((256, 256), dtype=np.uint8)
                cv2.circle(img, center, 64, 255, cv2.FILLED)
                print("Testing fsiv_compute_gradient_magnitude ... ",
                      end="", flush=True)
                dx, dy = my_fsiv_compute_derivate(img, 0, 3)
                my_grad = my_fsiv_compute_gradient_magnitude(dx, dy)
                your_grad = common_code.fsiv_compute_gradient_magnitude(dx, dy)
                norm_v = cv2.norm(my_grad, your_grad)
                if norm_v < 1e-6:
                    tests_passed += 1
                    print(" Ok!")
                else:
                    print(f" Test fail: norm_v={norm_v}")
            except Exception as e:
                print(f"Error: {e}")

        if test_to_execute in ("ALL", "fsiv_compute_gradient_histogram"):
            tests += 1
            try:
                img = np.random.uniform(
                    0.0, 256.0, (10, 10)).astype(np.float32)
                n_bins = int(np.random.randint(90, 110))
                print(
                    f"Testing fsiv_compute_gradient_histogram (n_bins={n_bins}) ... ", end="", flush=True)
                my_hist, my_max_grad = my_fsiv_compute_gradient_histogram(
                    img, n_bins)
                your_hist, your_max_grad = common_code.fsiv_compute_gradient_histogram(
                    img, n_bins)
                norm_hist = cv2.norm(my_hist, your_hist)
                norm_max_grad = abs(my_max_grad - your_max_grad)
                if norm_hist < 1e-6 and norm_max_grad < 1e-6:
                    tests_passed += 1
                    print(" Ok!")
                else:
                    print(
                        f" Test fail: norm_hist={norm_hist}, norm_max_grad={norm_max_grad}")
            except Exception as e:
                print(f"Error: {e}")

        if test_to_execute in ("ALL", "fsiv_compute_histogram_percentile"):
            tests += 1
            print("Testing fsiv_compute_histogram_percentile ... ")
            subtests = 0
            subtests_passed = 0

            try:
                subtests += 1
                print(
                    "\tfsiv_compute_histogram_percentile (p_value==0.0) ... ", end="", flush=True)
                test_hist = np.random.uniform(
                    0, 256, (256, 1)).astype(np.float32)
                test_hist = cv2.normalize(
                    test_hist, None, 1.0, 0.0, cv2.NORM_L1)
                my_p = my_fsiv_compute_histogram_percentile(test_hist, 0.0)
                your_p = common_code.fsiv_compute_histogram_percentile(
                    test_hist, 0.0)
                if abs(my_p - your_p) == 0:
                    subtests_passed += 1
                    print(" Ok!")
                else:
                    print(f" Test fail: my_p={my_p}, your_p={your_p}")
            except Exception as e:
                print(f"Error: {e}")

            try:
                subtests += 1
                print(
                    "\tfsiv_compute_histogram_percentile (p_value==1.0) ... ", end="", flush=True)
                test_hist = np.random.uniform(
                    0, 256, (256, 1)).astype(np.float32)
                test_hist = cv2.normalize(
                    test_hist, None, 1.0, 0.0, cv2.NORM_L1)
                my_p = my_fsiv_compute_histogram_percentile(test_hist, 1.0)
                your_p = common_code.fsiv_compute_histogram_percentile(
                    test_hist, 1.0)
                if abs(my_p - your_p) == 0:
                    subtests_passed += 1
                    print(" Ok!")
                else:
                    print(f" Test fail: my_p={my_p}, your_p={your_p}")
            except Exception as e:
                print(f"Error: {e}")

            try:
                subtests += 1
                p_value = round(float(np.random.uniform(0.1, 0.9)), 2)
                print(
                    f"\tfsiv_compute_histogram_percentile (p_value=={p_value}) ... ", end="", flush=True)
                test_hist = np.random.uniform(
                    0, 256, (256, 1)).astype(np.float32)
                test_hist = cv2.normalize(
                    test_hist, None, 1.0, 0.0, cv2.NORM_L1)
                my_p = my_fsiv_compute_histogram_percentile(test_hist, p_value)
                your_p = common_code.fsiv_compute_histogram_percentile(
                    test_hist, p_value)
                if abs(my_p - your_p) == 0:
                    subtests_passed += 1
                    print(" Ok!")
                else:
                    print(f" Test fail: my_p={my_p}, your_p={your_p}")
            except Exception as e:
                print(f"Error: {e}")

            if subtests == subtests_passed:
                tests_passed += 1

        if test_to_execute in ("ALL", "fsiv_histogram_idx_to_value"):
            tests += 1
            try:
                idx = int(np.random.randint(0, 11))
                n_bins = 11
                min_value = float(np.random.uniform(0, 5))
                max_value = float(np.random.uniform(10, 15))
                print(
                    f"Testing fsiv_compute_histogram_idx_to_value (idx={idx} n_bins={n_bins} max_value={max_value:.2f} min_value={min_value:.2f}) ... ", end="", flush=True)
                my_v = my_fsiv_histogram_idx_to_value(
                    idx, n_bins, max_value, min_value)
                your_v = common_code.fsiv_histogram_idx_to_value(
                    idx, n_bins, max_value, min_value)
                norm_v = abs(my_v - your_v)
                if norm_v < 1e-6:
                    tests_passed += 1
                    print(" Ok!")
                else:
                    print(f" Test fail: norm_v={norm_v}")
            except Exception as e:
                print(f"Error: {e}")

        if test_to_execute in ("ALL", "fsiv_thinning_edge_map"):
            tests += 1
            try:
                edge_map = cv2.getStructuringElement(
                    cv2.MORPH_ELLIPSE, (11, 11)) * 255
                print("Testing fsiv_thinning_edge_map ... ", end="", flush=True)
                my_thinned = my_fsiv_thinning_edge_map(edge_map)
                your_thinned = common_code.fsiv_thinning_edge_map(edge_map)
                norm_v = cv2.norm(my_thinned, your_thinned)
                if norm_v < 1e-6:
                    tests_passed += 1
                    print(" Ok!")
                else:
                    print(f" Test fail: norm_v={norm_v}")
            except Exception as e:
                print(f"Error: {e}")

        if test_to_execute in ("ALL", "fsiv_percentile_edge_detector"):
            tests += 1
            try:
                center = (int(np.random.randint(118, 138)),
                          int(np.random.randint(118, 138)))
                img = np.zeros((256, 256), dtype=np.float32)
                cv2.circle(img, center, 64, 128.0, cv2.FILLED)
                noise = np.random.normal(
                    0.0, 3.0, (256, 256)).astype(np.float32)
                img = np.clip(img + noise, 0, 255).astype(np.uint8)
                dx, dy = my_fsiv_compute_derivate(img, 1, 1)
                grad = my_fsiv_compute_gradient_magnitude(dx, dy)
                n_bins = int(np.random.randint(90, 110))
                th = round(float(np.random.uniform(0.6, 1.0)), 2)
                print(
                    f"Testing fsiv_percentile_edge_detector (n_bins={n_bins}, th={th}) ... ", end="", flush=True)
                my_edges = my_fsiv_percentile_edge_detector(grad, th, n_bins)
                your_edges = common_code.fsiv_percentile_edge_detector(
                    grad, th, n_bins)
                norm_v = cv2.norm(my_edges, your_edges)
                if norm_v < 1e-6:
                    tests_passed += 1
                    print(" Ok!")
                else:
                    print(f" Test fail: norm_v={norm_v}")
            except Exception as e:
                print(f"Error: {e}")

        if test_to_execute in ("ALL", "fsiv_otsu_edge_detector"):
            tests += 1
            try:
                center = (int(np.random.randint(118, 138)),
                          int(np.random.randint(118, 138)))
                img = np.zeros((256, 256), dtype=np.float32)
                cv2.circle(img, center, 64, 128.0, cv2.FILLED)
                noise = np.random.normal(
                    0.0, 3.0, (256, 256)).astype(np.float32)
                img = np.clip(img + noise, 0, 255).astype(np.uint8)
                dx, dy = my_fsiv_compute_derivate(img, 1, 1)
                grad = my_fsiv_compute_gradient_magnitude(dx, dy)
                print("Testing fsiv_otsu_edge_detector ... ", end="", flush=True)
                my_edges = my_fsiv_otsu_edge_detector(grad)
                your_edges = common_code.fsiv_otsu_edge_detector(grad)
                norm_v = cv2.norm(my_edges, your_edges)
                if norm_v < 1e-6:
                    tests_passed += 1
                    print(" Ok!")
                else:
                    print(f" Test fail: norm_v={norm_v}")
            except Exception as e:
                print(f"Error: {e}")

        if test_to_execute in ("ALL", "fsiv_canny_edge_detector"):
            tests += 1
            try:
                center = (int(np.random.randint(118, 138)),
                          int(np.random.randint(118, 138)))
                img = np.zeros((256, 256), dtype=np.float32)
                cv2.circle(img, center, 64, 128.0, cv2.FILLED)
                noise = np.random.normal(
                    0.0, 3.0, (256, 256)).astype(np.float32)
                img = np.clip(img + noise, 0, 255).astype(np.uint8)
                dx, dy = my_fsiv_compute_derivate(img, 1, 1)
                n_bins = 100
                th1 = float(np.random.randint(1, 30)) / 100.0
                th2 = float(np.random.randint(70, 99)) / 100.0
                print(
                    f"Testing fsiv_canny_edge_detector (th1={th1:.2f} th2={th2:.2f} n_bins={n_bins}) ... ", end="", flush=True)
                my_edges = my_fsiv_canny_edge_detector(
                    dx, dy, th1, th2, n_bins)
                your_edges = common_code.fsiv_canny_edge_detector(
                    dx, dy, th1, th2, n_bins)
                norm_v = cv2.norm(my_edges, your_edges)
                if norm_v < 1e-6:
                    tests_passed += 1
                    print(" Ok!")
                else:
                    print(f" Test fail: norm_v={norm_v}")
            except Exception as e:
                print(f"Error: {e}")

        if test_to_execute in ("ALL", "fsiv_compute_ground_truth_image"):
            tests += 1
            try:
                consensus_img = np.random.randint(
                    0, 20, (10, 15), dtype=np.uint8)
                consensus = float(np.random.randint(0, 100)) / 100.0
                print(
                    f"Testing fsiv_compute_ground_truth_image (consensus={consensus:.2f}) ... ", end="", flush=True)
                my_gt = my_fsiv_compute_ground_truth_image(
                    consensus_img, consensus)
                your_gt = common_code.fsiv_compute_ground_truth_image(
                    consensus_img, consensus)
                norm_v = cv2.norm(my_gt, your_gt)
                if norm_v < 1e-6:
                    tests_passed += 1
                    print(" Ok!")
                else:
                    print(f" Test fail: norm_v={norm_v}")
            except Exception as e:
                print(f"Error: {e}")

        if test_to_execute in ("ALL", "fsiv_compute_edge_detector_confusion_matrix"):
            tests += 1
            try:
                gt = np.random.randint(0, 2, (2, 10), dtype=np.uint8)
                pred = np.random.randint(0, 2, (2, 10), dtype=np.uint8)
                print(
                    "Testing fsiv_compute_edge_detector_confusion_matrix ... ", end="", flush=True)
                my_cm = my_fsiv_compute_edge_detector_confusion_matrix(
                    gt, pred)
                your_cm = common_code.fsiv_compute_edge_detector_confusion_matrix(
                    gt, pred)
                norm_v = cv2.norm(my_cm, your_cm)
                if norm_v < 1e-6:
                    tests_passed += 1
                    print(" Ok!")
                else:
                    print(f" Test fail: norm_v={norm_v}")
            except Exception as e:
                print(f"Error: {e}")

        if test_to_execute in ("ALL", "fsiv_compute_sensitivity"):
            tests += 1
            try:
                cm = np.random.randint(0, 100, (2, 2)).astype(np.float32)
                print("Testing fsiv_compute_sensitivity ... ", end="", flush=True)
                my_v = my_fsiv_compute_sensitivity(cm)
                your_v = common_code.fsiv_compute_sensitivity(cm)
                norm_v = abs(my_v - your_v)
                if norm_v < 1e-6:
                    tests_passed += 1
                    print(" Ok!")
                else:
                    print(f" Test fail: norm_v={norm_v}")
            except Exception as e:
                print(f"Error: {e}")

        if test_to_execute in ("ALL", "fsiv_compute_precision"):
            tests += 1
            try:
                cm = np.random.randint(0, 100, (2, 2)).astype(np.float32)
                print("Testing fsiv_compute_precision ... ", end="", flush=True)
                my_v = my_fsiv_compute_precision(cm)
                your_v = common_code.fsiv_compute_precision(cm)
                norm_v = abs(my_v - your_v)
                if norm_v < 1e-6:
                    tests_passed += 1
                    print(" Ok!")
                else:
                    print(f" Test fail: norm_v={norm_v}")
            except Exception as e:
                print(f"Error: {e}")

        if test_to_execute in ("ALL", "fsiv_compute_F1_score"):
            tests += 1
            try:
                cm = np.random.randint(0, 100, (2, 2)).astype(np.float32)
                print("Testing fsiv_compute_F1_score ... ", end="", flush=True)
                my_v = my_fsiv_compute_F1_score(cm)
                your_v = common_code.fsiv_compute_F1_score(cm)
                norm_v = abs(my_v - your_v)
                if norm_v < 1e-6:
                    tests_passed += 1
                    print(" Ok!")
                else:
                    print(f" Test fail: norm_v={norm_v}")
            except Exception as e:
                print(f"Error: {e}")

    except Exception as e:
        sys.stderr.write(f"Caught exception: {e}\n")

    if tests == 0:
        sys.stderr.write(f"Error: unknown test '{test_to_execute}'.\n")
        parser.print_help()
        return 1

    if test_to_execute == "ALL" and tests > 0:
        print(
            f"Tests passed ({int((100.0 * tests_passed) / tests)}%): {tests_passed} / {tests}")

    return 0 if tests == tests_passed else 1


if __name__ == "__main__":
    sys.exit(main())
