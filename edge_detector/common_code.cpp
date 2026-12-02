#include <opencv2/core/core.hpp>
#include <opencv2/imgproc/imgproc.hpp>
#include "common_code.hpp"

void fsiv_compute_derivate(cv::Mat const &img, cv::Mat &dx, cv::Mat &dy, int g_r,
                           int s_ap)
{
    CV_Assert(img.type() == CV_8UC1);
    // TODO
    // Remember: if g_r > 0 apply a previous Gaussian Blur operation with kernel size 2*g_r+1.
    // Hint: use Sobel operator to compute derivate.

    //
    CV_Assert(dx.size() == img.size());
    CV_Assert(dy.size() == dx.size());
    CV_Assert(dx.type() == CV_32FC1);
    CV_Assert(dy.type() == CV_32FC1);
}

void fsiv_compute_gradient_magnitude(cv::Mat const &dx, cv::Mat const &dy,
                                     cv::Mat &gradient)
{
    CV_Assert(dx.size() == dy.size());
    CV_Assert(dx.type() == CV_32FC1);
    CV_Assert(dy.type() == CV_32FC1);

    // TODO
    // Hint: use cv::magnitude.

    //

    CV_Assert(gradient.size() == dx.size());
    CV_Assert(gradient.type() == CV_32FC1);
}

void fsiv_compute_gradient_histogram(cv::Mat const &gradient, int n_bins, cv::Mat &hist, float &max_gradient)
{
    // TODO
    // Hint: use cv::minMaxLoc to get the maximum gradient value.
    // Hint: use calcHist to compute a histogram of gradient values in the range
    // {0, max_gradient} with n_bins bins.

    //
    CV_Assert(max_gradient > 0.0);
    CV_Assert(hist.rows == n_bins);
}

int fsiv_compute_histogram_percentile(cv::Mat const &hist, float percentile)
{
    CV_Assert(percentile >= 0.0 && percentile <= 1.0);
    CV_Assert(hist.type() == CV_32FC1);
    CV_Assert(hist.cols == 1);
    int idx = -1;
    // TODO
    // Hint: use cv::sum to compute the histogram area.
    // Remember: The percentile p is the first i that sum{h[0], h[1], ..., h[i]} >= p

    //
    CV_Assert(idx >= 0 && idx < hist.rows);
    CV_Assert(idx == 0 || cv::sum(hist(cv::Range(0, idx), cv::Range::all()))[0] / cv::sum(hist)[0] < percentile);
    CV_Assert(cv::sum(hist(cv::Range(0, idx + 1), cv::Range::all()))[0] / cv::sum(hist)[0] >= percentile);
    return idx;
}

float fsiv_histogram_idx_to_value(int idx, int n_bins, float max_value,
                                  float min_value)
{
    CV_Assert(idx >= 0);
    CV_Assert(idx < n_bins);
    float value = 0.0;
    // TODO
    // Remember: Map integer range [0, n_bins) into float
    // range [min_value, max_value)

    //
    CV_Assert(value >= min_value);
    CV_Assert(value < max_value);
    return value;
}

cv::Mat fsiv_thinning_edge_map(cv::Mat const &edge_map)
{
    CV_Assert(edge_map.type() == CV_8UC1);
    cv::Mat thinned_edge_map;
    // TODO
    // We could use cv::ximgproc::thinning but you need to compile the separated OpenCV
    // extra module "ximgproc". We are going to implement a less effective but simpler
    // thinning algorithm based on distance transform and morphological dilation.
    //
    // Hint: Use distance L2 and kernel with size 5 in cv::distanceTransform()
    // to get the distance of a white pixel(edge) to the closest black
    // pixel(non-edge).
    // Hint: We want 4-connected thinning so use a 3x3 cross like structuring
    // element in cv::dilate().
    // Hint: use cv::compare() to compare equality between dist. transformed
    // image and its dilated version, giving a mask of maximum local distance
    // pixels.
    // Hist: use cv::bitwise_and() to compute the intersection between
    // original_edge map and maximum local distance map.

    //
    CV_Assert(thinned_edge_map.type() == CV_8UC1);
    CV_Assert(thinned_edge_map.size() == edge_map.size());
    return thinned_edge_map;
}

void fsiv_percentile_edge_detector(cv::Mat const &gradient, cv::Mat &edges,
                                   float th, int n_bins)
{
    CV_Assert(gradient.type() == CV_32FC1);

    // TODO
    // Remember: use all the other fsiv_xxx to compute histogram and
    // percentiles.
    // Remember: use fsiv_histogram_idx_to_value to map
    // {0, ..., n_bins} histogram range to {0.0, ..., max_grad} gradient range.
    // Hint: use "operator >=" to threshold the gradient magnitude image.

    //
    CV_Assert(edges.type() == CV_8UC1);
    CV_Assert(edges.size() == gradient.size());
}

void fsiv_otsu_edge_detector(cv::Mat const &gradient, cv::Mat &edges)
{
    CV_Assert(gradient.type() == CV_32FC1);

    // TODO
    // Hint: to use cv::threshold properly you must first normalize input
    // gradient into rango [0, 255] and convert it to CV_8U
    //

    //
    CV_Assert(edges.type() == CV_8UC1);
    CV_Assert(edges.size() == gradient.size());
}

void fsiv_canny_edge_detector(cv::Mat const &dx, cv::Mat const &dy, cv::Mat &edges,
                              float th1, float th2, int n_bins)
{
    CV_Assert(dx.size() == dy.size());
    CV_Assert(th1 < th2);

    // TODO
    // Hint: convert the intput derivatives to CV_16C1 to be used with canny.
    // Remember: th1 and th2 are given as percentiles so you must transform to
    //           gradient range to be used in canny method.
    // Remember: we compute gradients with L2_NORM so we must indicate this in
    //           the canny method too.

    //
    CV_Assert(edges.type() == CV_8UC1);
    CV_Assert(edges.size() == dx.size());
}

cv::Mat fsiv_compute_laplacian(const cv::Mat &input, int g_r, int lap_r)
{
    CV_Assert(input.type() == CV_8UC1);
    CV_Assert(g_r >= 0);
    CV_Assert(lap_r >= 0 && lap_r <= 3);
    cv::Mat lap;
    // TODO
    // Remember: g_r == 0 means don't blurring.
    // Hint: Use cv::Laplacian to compute the Laplacian.
    // Remember: We want the output has CV_64F type.

    //
    CV_Assert(lap.size() == input.size());
    CV_Assert(lap.type() == CV_64FC1);
    return lap;
}

cv::Mat fsiv_compute_zero_crossings(const cv::Mat &lap, double threshold, int neighboring_type)
{
    CV_Assert(lap.type() == CV_64FC1);
    cv::Mat output;
    // TODO
    // Remember: we only process the inners image points, outer points will be
    // no border points.
    // Hint: use shifted windows with respecto to the inner window to compute
    // the signs and strengths without loops.
    // Remember: use >= to test the threshold.

    //
    CV_Assert(output.size() == lap.size());
    CV_Assert(output.type() == CV_8UC1);
    return output;
}

void fsiv_marr_hildreth_edge_detector(const cv::Mat &input, cv::Mat &edges,
                                      int g_r, double threshold, int lap_r,
                                      int n_type, cv::Mat *lap_)
{
    CV_Assert(input.type() == CV_8UC1);
    CV_Assert(g_r >= 0);
    CV_Assert(threshold >= 0.0);
    CV_Assert(lap_r >= 0 && lap_r <= 3);
    CV_Assert(n_type >= 0);
    cv::Mat lap;
    // TODO
    // Remember: Use lap matrix variable to save the Laplacian of input.
    // Remember: the edges will be the zero crossings of the Laplacian.

    //
    if (lap_)
        *lap_ = lap;
    CV_Assert(edges.size() == input.size());
    CV_Assert(edges.type() == CV_8UC1);
}

void fsiv_compute_ground_truth_image(cv::Mat const &consensus_img,
                                     float min_consensus, cv::Mat &gt)
{
    //! TODO
    // Hint: use cv::normalize to normalize consensus_img into range (0, 100)
    // Hint: use "operator >=" to threshold the consensus image.

    //
    CV_Assert(consensus_img.size() == gt.size());
    CV_Assert(gt.type() == CV_8UC1);
}

void fsiv_compute_edge_detector_confusion_matrix(cv::Mat const &gt, cv::Mat const &pred, cv::Mat &cm)
{
    CV_Assert(gt.type() == CV_8UC1);
    CV_Assert(pred.type() == CV_8UC1);
    CV_Assert(gt.size() == pred.size());

    // TODO
    // Remember: a edge detector confusion matrix is a 2x2 matrix where the
    // rows are ground truth {Positive: "is edge", Negative: "is not edge"} and
    // the columns are the predictions labels {"is edge", "is not edge"}
    // A pixel value means edge if it is <> 0, else is a "not edge" pixel.
    // Hint: try to use vectorized code by using bitwise_and/not and cv::sum.

    //
    CV_Assert(cm.type() == CV_32FC1);
    CV_Assert(cv::abs(cv::sum(cm)[0] - (gt.rows * gt.cols)) < 1.0e-6);
}

float fsiv_compute_sensitivity(cv::Mat const &cm)
{
    CV_Assert(cm.type() == CV_32FC1);
    CV_Assert(cm.size() == cv::Size(2, 2));
    float sensitivity = 0.0;
    // TODO
    // Hint: see https://en.wikipedia.org/wiki/Confusion_matrix

    //
    return sensitivity;
}

float fsiv_compute_precision(cv::Mat const &cm)
{
    CV_Assert(cm.type() == CV_32FC1);
    CV_Assert(cm.size() == cv::Size(2, 2));
    float precision = 0.0;
    // TODO
    // Hint: see https://en.wikipedia.org/wiki/Confusion_matrix

    //
    return precision;
}

float fsiv_compute_F1_score(cv::Mat const &cm)
{
    CV_Assert(cm.type() == CV_32FC1);
    CV_Assert(cm.size() == cv::Size(2, 2));
    float F1 = 0.0;
    // TODO
    // Hint: see https://en.wikipedia.org/wiki/Confusion_matrix

    //
    return F1;
}
