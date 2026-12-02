# pyrefly: ignore [missing-import]
import cv2
# pyrefly: ignore [missing-import]
import numpy as np


def fsiv_compute_derivate(img: np.ndarray, g_r: int, s_ap: int = 1) -> tuple[np.ndarray, np.ndarray]:
    """
    Compute image derivatives.

    :param img: input image (CV_8UC1).
    :param g_r: gaussian radius used to do a gaussian blur (2*g_r+1). Value 0 means don't filter.
    :param s_ap: Sobel kernel size.
    :return: (dx, dy) x-axis and y-axis derivatives (CV_32FC1).
    """
    assert img.ndim == 2 and img.dtype == np.uint8, "img must be CV_8UC1"
    dx = None
    dy = None
    # TODO
    # Remember: if g_r > 0 apply a previous Gaussian Blur operation with kernel size 2*g_r+1.
    # Hint: use Sobel operator to compute derivate.

    #
    assert dx.shape == img.shape, "dx size must match img size"
    assert dy.shape == dx.shape, "dy size must match dx size"
    assert dx.dtype == np.float32, "dx must be CV_32FC1"
    assert dy.dtype == np.float32, "dy must be CV_32FC1"
    return dx, dy


def fsiv_compute_gradient_magnitude(dx: np.ndarray, dy: np.ndarray) -> np.ndarray:
    """
    Compute gradient magnitude.

    :param dx: x-axis derivative (CV_32FC1).
    :param dy: y-axis derivative (CV_32FC1).
    :return: gradient magnitude (CV_32FC1).
    """
    assert dx.shape == dy.shape, "dx and dy must have the same size"
    assert dx.dtype == np.float32, "dx must be CV_32FC1"
    assert dy.dtype == np.float32, "dy must be CV_32FC1"
    mag = None
    # TODO
    # Hint: use cv::magnitude.

    #
    assert mag.shape == dx.shape, "gradient size must match dx size"
    assert mag.dtype == np.float32, "gradient must be CV_32FC1"
    return mag


def fsiv_compute_gradient_histogram(mag: np.ndarray, n_bins: int) -> tuple[np.ndarray, float]:
    """
    Compute gradient histogram.

    :param gradient: gradient magnitude (CV_32FC1).
    :param n_bins: number of histogram bins.
    :return: (hist, max_gradient) where hist has shape (n_bins, 1) and type float32,
             and max_gradient is the maximum gradient value.
    """
    assert mag.ndim == 2 and mag.dtype == np.float32, "gradient must be CV_32FC1"

    hist = None
    max_gradient = 0.0
    # TODO
    # Hint: use cv::minMaxLoc to get the maximum gradient value.
    # Hint: use calcHist to compute a histogram of gradient values in the range
    # {0, max_gradient} with n_bins bins.

    #
    assert max_gradient > 0.0, "max_gradient must be > 0.0"
    assert hist.shape[0] == n_bins, "hist rows must equal n_bins"
    return hist, max_gradient


def fsiv_compute_histogram_percentile(hist: np.ndarray, percentile: float) -> int:
    """
    Compute the histogram index corresponding with a percentile.

    :param hist: the histogram (CV_32FC1, single column).
    :param percentile: the percentile to find (in [0.0, 1.0]).
    :return: the histogram index corresponding with the percentile.
    """
    assert 0.0 <= percentile <= 1.0, "percentile must be in [0.0, 1.0]"
    assert hist.dtype == np.float32, "hist must be CV_32FC1"
    assert hist.ndim == 1 or (
        hist.ndim == 2 and hist.shape[1] == 1), "hist must have 1 column"
    idx = 0
    # TODO
    # Hint: use cv2.sumElems to compute the histogram area.
    # Remember: The percentile p is the first i that
    # sum{h[0], h[1], ..., h[i]} >= p

    #
    assert 0 <= idx < hist.shape[0], "idx must be within histogram bounds"
    return idx


def fsiv_histogram_idx_to_value(idx: int, n_bins: int, max_value: float,
                                min_value: float = 0.0) -> float:
    """
    Maps from integer range [0, n_bins) to float range [min_value, max_value).

    :param idx: input index.
    :param n_bins: number of bins.
    :param max_value: maximum output range value.
    :param min_value: minimum output range value.
    :return: the mapped value.
    """
    assert 0 <= idx < n_bins, "idx must be in [0, n_bins) range."
    value = min_value
    # TODO
    # Remember: Map integer range [0, n_bins) into float
    # range [min_value, max_value)

    #
    assert min_value <= value < max_value, "value must be in [min_value, max_value] range."
    return value


def fsiv_thinning_edge_map(edge_map: np.ndarray) -> np.ndarray:
    """
    Thin the edge map using distance transform and morphological dilation.

    :param edge_map: the input edge map (CV_8UC1).
    :return: the thinned edge map (CV_8UC1).
    """
    assert edge_map.ndim == 2 and edge_map.dtype == np.uint8, "edge_map must be CV_8UC1"
    thinned_edge_map = None
    # TODO
    # We could use cv::ximgproc::thinning but you need to compile the separated OpenCV
    # extra module "ximgproc". We are going to implement a less effective but simpler
    # thinning algorithm based on distance transform and morphological dilation.
    #
    # Hint: Use distance L2 and kernel with size 5 in cv::distanceTransform()
    # to get the distance of a white pixel(edge) to the closest black
    # pixel(non-edge).
    # Hint: We want 4-connected thinning so use a 3x3 cross like structuring
    # element in cv2.dilate().
    # Hint: use cv2.compare() to compare equality between dist. transformed
    # image and its dilated version, giving a mask of maximum local distance
    # pixels.
    # Hist: use cv2.bitwise_and() to compute the intersection between
    # original_edge map and maximum local distance map.

    #
    assert thinned_edge_map.dtype == np.uint8, "thinned_edge_map must be CV_8UC1"
    assert thinned_edge_map.shape == edge_map.shape, "thinned_edge_map must have the same size as edge_map"
    return thinned_edge_map


def fsiv_percentile_edge_detector(gradient: np.ndarray, th: float,
                                  n_bins: int = 100) -> np.ndarray:
    """
    Detect borders using the percentile method.

    :param gradient: input magnitude (CV_32FC1).
    :param th: gradient percentile used as threshold.
    :param n_bins: number of histogram bins.
    :return: edges, the detected borders (CV_8UC1).
    """
    assert gradient.ndim == 2 and gradient.dtype == np.float32, "gradient must be CV_32FC1"
    edges = None
    # TODO
    # Remember: use all the other fsiv_xxx to compute histogram and percentiles.
    # Remember: use fsiv_histogram_idx_to_value to map
    # {0, ..., n_bins} histogram range to {0.0, ..., max_grad} gradient range.
    # Hint: cv2.compare() to threshold the gradient magnitude image.

    #
    assert edges.dtype == np.uint8, "edges must be CV_8UC1"
    assert edges.shape == gradient.shape, "edges size must match gradient size"
    return edges


def fsiv_otsu_edge_detector(gradient: np.ndarray) -> np.ndarray:
    """
    Detect borders using the Otsu method.

    :param gradient: input magnitude (CV_32FC1).
    :return: edges, the detected borders (CV_8UC1).
    """
    assert gradient.ndim == 2 and gradient.dtype == np.float32, "gradient must be CV_32FC1"
    edges = None
    # TODO
    # Hint: to use cv::threshold properly you must first normalize input
    # gradient into rango [0, 255] and convert it to np.uint8 using the
    # ndarray.astype(np.uint8) method.
    #

    #
    assert edges.dtype == np.uint8, "edges must be CV_8UC1"
    assert edges.shape == gradient.shape, "edges size must match gradient size"
    return edges


def fsiv_canny_edge_detector(dx: np.ndarray, dy: np.ndarray,
                             th1: float = 0.2, th2: float = 0.8,
                             n_bins: int = 100, *,
                             th_low: float = None,
                             th_high: float = None) -> np.ndarray:
    """
    Detect borders using the Canny method.

    :param dx: x-axis derivative (CV_32FC1).
    :param dy: y-axis derivative (CV_32FC1).
    :param th1: gradient percentile used as low threshold (th1 < th2).
    :param th2: gradient percentile used as high threshold.
    :param n_bins: number of histogram bins.
    :param th_low: alias for th1.
    :param th_high: alias for th2.
    :return: edges, the detected borders (CV_8UC1).
    """
    if th_low is not None:
        th1 = th_low
    if th_high is not None:
        th2 = th_high

    assert dx.shape == dy.shape, "dx and dy must have the same size"
    assert th1 < th2, "th1 must be < th2"
    edges = None
    # TODO
    # Hint: convert the input derivatives to CV_16C1 to be used with canny using
    # ndarray.astype(np.int16) method.
    # Remember: th1 and th2 are given as percentiles so you must transform to
    #           gradient range to be used in canny method.
    # Remember: we compute gradients with L2_NORM so we must indicate this in
    #           the canny method too.

    #
    assert edges.dtype == np.uint8, "edges must be CV_8UC1"
    assert edges.shape == dx.shape, "edges size must match dx size"
    return edges


def fsiv_compute_ground_truth_image(consensus_img: np.ndarray,
                                    min_consensus: float) -> np.ndarray:
    """
    Computes the ground truth image from a consensus image.

    The value of a pixel in the consensus image means the number of experts
    who think that pixel is an "edge".

    :param consensus_img: the consensus image (CV_8UC1).
    :param min_consensus: the minimum consensus value to consider a pixel as edge (in [0, 100]).
    :return: the computed ground truth image (CV_8UC1).
    """
    assert consensus_img.ndim == 2 and consensus_img.dtype == np.uint8, "consensus_img must be CV_8UC1"
    gt_img = None
    # TODO
    # Hint: use cv2.normalize to normalize consensus_img into range (0, 100)
    # Hint: use cv2.compare() with operator >= to threshold the consensus image.

    #
    assert consensus_img.shape == gt_img.shape, "gt size must match consensus_img size"
    assert gt_img.dtype == np.uint8, "gt must be CV_8UC1"
    return gt_img


def fsiv_compute_edge_detector_confusion_matrix(gt: np.ndarray, pred: np.ndarray) -> np.ndarray:
    """
    Compute the edge detector confusion matrix.

    A confusion matrix is a 2x2 matrix where:
      - The first row represents the ground truth: [edge, non-edge].
      - The first column represents predicted: [edge, non-edge].
      Row 0: ground truth is edge (gt != 0) -> [TP, FN]
      Row 1: ground truth is non-edge (gt == 0) -> [FP, TN]

    :param gt: ground truth image (CV_8UC1).
    :param pred: predicted edges image (CV_8UC1).
    :return: confusion matrix (2x2, CV_32FC1).
    """
    assert gt.ndim == 2 and gt.dtype == np.uint8, "gt must be CV_8UC1"
    assert pred.ndim == 2 and pred.dtype == np.uint8, "pred must be CV_8UC1"
    assert gt.shape == pred.shape, "gt and pred must have the same size"
    cm = None
    # TODO
    # Remember: a edge detector confusion matrix is a 2x2 matrix where the
    # rows are ground truth {Positive: "is edge", Negative: "is not edge"} and
    # the columns are the predictions labels {"is edge", "is not edge"}
    # Hint: try to use vectorized code by using logical bitwise operators and
    # np.count_nonzero().

    #
    assert cm.dtype == np.float32, "cm must be CV_32FC1"
    assert abs(float(np.sum(cm)) - float(gt.shape[0] * gt.shape[1])) < 1.0e-6
    return cm


def fsiv_compute_sensitivity(cm: np.ndarray) -> float:
    """
    Compute the sensitivity score (Recall = TP / (TP + FN)).

    :param cm: confusion matrix (2x2, CV_32FC1).
    :return: the score.
    """
    assert cm.shape == (
        2, 2) and cm.dtype == np.float32, "cm must be 2x2 CV_32FC1"
    sensitivity = 0.0
    # TODO
    # Hint: see https://en.wikipedia.org/wiki/Confusion_matrix

    #
    return sensitivity


def fsiv_compute_precision(cm: np.ndarray) -> float:
    """
    Compute the precision score (Precision = TP / (TP + FP)).

    :param cm: confusion matrix (2x2, CV_32FC1).
    :return: the score.
    """
    assert cm.shape == (
        2, 2) and cm.dtype == np.float32, "cm must be 2x2 CV_32FC1"
    precision = 0.0
    # TODO
    # Hint: see https://en.wikipedia.org/wiki/Confusion_matrix

    #
    return precision


def fsiv_compute_F1_score(cm: np.ndarray) -> float:
    """
    Compute the F1 score.

    :param cm: confusion matrix (2x2, CV_32FC1).
    :return: the score.
    """
    assert cm.shape == (
        2, 2) and cm.dtype == np.float32, "cm must be 2x2 CV_32FC1"
    f1 = 0.0
    # TODO
    # Hint: see https://en.wikipedia.org/wiki/Confusion_matrix

    #
    return f1
