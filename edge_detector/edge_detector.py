#!/usr/bin/env python3
"""
Edge detector v0.0
Versión Python 3 equivalente a edge_detector.cpp
"""

import sys
import argparse
import cv2
import numpy as np

from common_code import (
    fsiv_compute_derivate,
    fsiv_compute_gradient_magnitude,
    fsiv_compute_gradient_histogram,
    fsiv_compute_histogram_percentile,
    fsiv_histogram_idx_to_value,
    fsiv_thinning_edge_map,
    fsiv_percentile_edge_detector,
    fsiv_otsu_edge_detector,
    fsiv_canny_edge_detector,
    fsiv_compute_ground_truth_image,
    fsiv_compute_edge_detector_confusion_matrix,
    fsiv_compute_sensitivity,
    fsiv_compute_precision,
    fsiv_compute_F1_score,
)


class Parameters:
    def __init__(self):
        self.input: np.ndarray = None
        self.gt_img: np.ndarray = None
        self.edges: np.ndarray = None
        self.dx: np.ndarray = None
        self.dy: np.ndarray = None
        self.gradient: np.ndarray = None
        self.n_bins: int = 100
        self.g_r: int = 1
        self.th2: int = 80
        self.th1: int = 20
        self.s_ap: int = 1
        self.method: int = 0
        self.interactive: bool = False
        self.consensus: float = 50.0
        self.thinning: bool = False


DETECTORS_NAMES = [
    "PERCENTILE",
    "OTSU",
    "CANNY",
]


def draw_histogram(hist: np.ndarray, width: int, height: int,
                   color: tuple = (0, 0, 0)) -> np.ndarray:
    """
    Crear imagen en negro para dibujar el histograma.
    """
    hist_image = np.zeros((height, width, 3), dtype=np.uint8)

    if hist is None or hist.size == 0 or hist.shape[0] <= 0:
        return hist_image

    hist_size = hist.shape[0]

    normalized_hist = cv2.normalize(hist, None, 0, height * 0.9, cv2.NORM_MINMAX, -1)

    bin_width = width // hist_size

    for i in range(hist_size):
        bin_height = int(normalized_hist.flat[i])

        pt1 = (i * bin_width, height)
        pt2 = ((i + 1) * bin_width, height - bin_height)
        color_ = color
        if color == (0, 0, 0):
            color_ = (
                int(np.random.randint(100, 256)),
                int(np.random.randint(100, 256)),
                int(np.random.randint(100, 256)),
            )

        cv2.rectangle(hist_image, pt1, pt2, color_, -1)

    return hist_image


def do_the_process(params: Parameters):
    params.dx, params.dy = fsiv_compute_derivate(
        params.input, params.g_r, 2 * params.s_ap + 1
    )
    params.gradient = fsiv_compute_gradient_magnitude(params.dx, params.dy)

    if params.method == 0:
        params.edges = fsiv_percentile_edge_detector(
            params.gradient, params.th2 / 100.0, params.n_bins
        )
    elif params.method == 1:
        params.edges = fsiv_otsu_edge_detector(params.gradient)
    elif params.method == 2:
        params.edges = fsiv_canny_edge_detector(
            params.dx, params.dy,
            params.th1 / 100.0, params.th2 / 100.0, params.n_bins
        )
    else:
        raise RuntimeError("Method not implemented.")

    if params.thinning and (params.method == 0 or params.method == 1):
        params.edges = fsiv_thinning_edge_map(params.edges)

    if params.gt_img is not None and params.gt_img.size > 0:
        gt_img = fsiv_compute_ground_truth_image(params.gt_img, params.consensus)
        cv2.imshow("GROUND TRUTH", gt_img)
        cm = fsiv_compute_edge_detector_confusion_matrix(gt_img, params.edges)
        print(f"Method      : {DETECTORS_NAMES[params.method]}")
        print(f"GT consensus: {params.consensus:g}%")
        print(f"sensitivity : {fsiv_compute_sensitivity(cm)}")
        print(f"precision   : {fsiv_compute_precision(cm)}")
        print(f"F1          : {fsiv_compute_F1_score(cm)}")
        print()

    if params.interactive:
        grad_hist, max_grad = fsiv_compute_gradient_histogram(params.gradient, 100)
        cv2.imshow("GRADIENT HIST", draw_histogram(grad_hist, 200, 100))
        cv2.imshow("GRADIENT", params.gradient / max_grad)
        cv2.imshow(DETECTORS_NAMES[params.method], params.edges)


def main() -> int:
    ret_code = 0

    try:
        parser = argparse.ArgumentParser(
            description="Edge detector v0.0",
            add_help=False
        )
        parser.add_argument("-h", "--help", "-?", "--usage", action="help", default=argparse.SUPPRESS,
                            help="print this message")
        parser.add_argument("-i", "--interactive", action="store_true",
                            help="Activate interactive mode.")
        parser.add_argument("-s_ap", "--s_ap", type=int, default=1,
                            help="Sobel kernel aperture radio: 0, 1, 2, 3")
        parser.add_argument("-n_bins", "--n_bins", type=int, default=100,
                            help="Gradient histogram size")
        parser.add_argument("-g_r", "--g_r", type=int, default=1,
                            help="radius of gaussian filter (2r+1). Value 0 means don't filter.")
        parser.add_argument("-th", "--th", type=float, default=0.8,
                            help="Gradient percentile used as threshold for the gradient percentile detector (th2 for canny).")
        parser.add_argument("-th1", "--th1", type=float, default=0.2,
                            help="Gradient percentile used as th1 threshold for the Canny detector (th1 < th).")
        parser.add_argument("-thinning", "--thinning", action="store_true",
                            help="If set, the output edges are thinned (only for percentile and otsu detectors).")
        parser.add_argument("-m", "--method", type=int, default=0,
                            help="Detector used: 0:percentile detector, 1:Otsu detector, 2:canny detector")
        parser.add_argument("-c", "--consensus", type=float, default=50.0,
                            help="If a ground truth was given, use greater to c%% consensus to generate ground truth.")
        parser.add_argument("input", help="input image.")
        parser.add_argument("output", help="output image.")
        parser.add_argument("ground_truth", nargs="?", default="",
                            help="optional ground truth image to compute the detector metrics.")

        args = parser.parse_args()

        input_fname = args.input
        output_fname = args.output
        gt_fname = args.ground_truth
        n_bins = args.n_bins
        g_r = args.g_r
        th2 = args.th
        th1 = args.th1
        s_ap = args.s_ap
        method = args.method
        consensus = args.consensus
        interactive = args.interactive
        thinning = args.thinning

        img = cv2.imread(input_fname, cv2.IMREAD_GRAYSCALE)
        if img is None:
            sys.stderr.write(f"Error: cannot read image: {input_fname}\n")
            return 1

        gt_img = None
        if gt_fname != "":
            gt_img = cv2.imread(gt_fname, cv2.IMREAD_GRAYSCALE)
            if gt_img is None:
                sys.stderr.write(f"Error: cannot read ground truth image: {gt_fname}\n")
                return 1

        params = Parameters()
        params.input = img
        params.gt_img = gt_img
        params.n_bins = n_bins
        params.g_r = g_r
        params.s_ap = s_ap
        params.th1 = int(round(th1 * 100))
        params.th2 = int(round(th2 * 100))
        params.method = method
        params.interactive = interactive
        params.consensus = consensus
        params.thinning = thinning

        if interactive:
            cv2.namedWindow("ORIGINAL", cv2.WINDOW_AUTOSIZE + cv2.WINDOW_GUI_EXPANDED)
            cv2.namedWindow("GRADIENT", cv2.WINDOW_AUTOSIZE + cv2.WINDOW_GUI_EXPANDED)
            cv2.namedWindow("GRADIENT HIST", cv2.WINDOW_NORMAL + cv2.WINDOW_GUI_EXPANDED)
            cv2.namedWindow("GROUND TRUTH", cv2.WINDOW_AUTOSIZE + cv2.WINDOW_GUI_EXPANDED)
            cv2.namedWindow("PERCENTILE", cv2.WINDOW_AUTOSIZE + cv2.WINDOW_GUI_EXPANDED)
            cv2.namedWindow("OTSU", cv2.WINDOW_AUTOSIZE + cv2.WINDOW_GUI_EXPANDED)
            cv2.namedWindow("CANNY", cv2.WINDOW_AUTOSIZE + cv2.WINDOW_GUI_EXPANDED)

            cv2.imshow("ORIGINAL", img)
            cv2.namedWindow("PARAMETERS", cv2.WINDOW_NORMAL)

            initializing = True
            updating_th = False

            def on_change_s_ap(count):
                if initializing:
                    return
                params.s_ap = count
                do_the_process(params)

            def on_change_g_r(count):
                if initializing:
                    return
                params.g_r = count
                do_the_process(params)

            def on_change_th1(count):
                nonlocal updating_th
                if initializing or updating_th:
                    return
                params.th1 = count
                if params.th1 >= params.th2:
                    params.th1 = params.th2 - 1
                    updating_th = True
                    cv2.setTrackbarPos("TH1", "PARAMETERS", params.th1)
                    updating_th = False
                do_the_process(params)

            def on_change_th2(count):
                nonlocal updating_th
                if initializing or updating_th:
                    return
                params.th2 = count
                if params.th1 >= params.th2:
                    params.th2 = params.th1 + 1
                    updating_th = True
                    cv2.setTrackbarPos("TH2", "PARAMETERS", params.th2)
                    updating_th = False
                do_the_process(params)

            def on_change_method(count):
                if initializing:
                    return
                params.method = count
                do_the_process(params)

            def on_change_consensus(count):
                if initializing:
                    return
                params.consensus = float(count)
                do_the_process(params)

            def on_change_thinning(count):
                if initializing:
                    return
                params.thinning = (count != 0)
                do_the_process(params)

            cv2.createTrackbar("S_AP", "PARAMETERS", params.s_ap, 3, on_change_s_ap)
            cv2.createTrackbar("G_R", "PARAMETERS", params.g_r, 15, on_change_g_r)
            cv2.createTrackbar("TH1", "PARAMETERS", params.th1, 100, on_change_th1)
            cv2.createTrackbar("TH2", "PARAMETERS", params.th2, 100, on_change_th2)
            cv2.createTrackbar("method", "PARAMETERS", params.method, 2, on_change_method)
            cv2.createTrackbar("Thinning", "PARAMETERS", 1 if params.thinning else 0, 1, on_change_thinning)

            if params.gt_img is not None and params.gt_img.size > 0:
                cv2.createTrackbar("consensus", "PARAMETERS", int(params.consensus), 100, on_change_consensus)

            initializing = False

            do_the_process(params)

            key = 0
            while key != 13 and key != 27:
                key = cv2.waitKey(0) & 0xFF
            if key != 27:
                if not cv2.imwrite(output_fname, params.edges):
                    sys.stderr.write(f"Error: could not save the result in file '{output_fname}'.\n")
                    return 1
        else:
            do_the_process(params)
            if not cv2.imwrite(output_fname, params.edges):
                sys.stderr.write(f"Error: could not save the result in file '{output_fname}'.\n")
                return 1

    except Exception as e:
        sys.stderr.write(f"Capturada excepcion: {e}\n")
        ret_code = 1

    return ret_code


if __name__ == "__main__":
    sys.exit(main())
