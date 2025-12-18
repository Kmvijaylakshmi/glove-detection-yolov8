## Q1: Choosing the Right Approach
For identifying whether a product is missing its label, object detection is the most suitable approach because it can both locate and verify the presence of the label. Classification cannot localize the label, while segmentation would be unnecessarily complex. Detection offers a good balance of speed and accuracy. If detection fails due to very small labels, I would fall back to high-resolution classification on cropped regions.

## Q2: Debugging a Poorly Performing Model
I would start by visualizing predictions on both training and factory images to identify domain shift. Then I would compare lighting, camera angles, and resolution differences. I would inspect annotation quality and class imbalance. Confidence score distributions would be analyzed. Finally, I would fine-tune the model using a small set of factory images.

## Q3: Accuracy vs Real Risk
Accuracy alone is not sufficient when missing defective products has serious consequences. Recall is more important because false negatives are costly. Precision-recall trade-offs provide better insight. I would prioritize high recall for defective products. Thresholds should be adjusted based on business risk.

## Q4: Annotation Edge Cases
Blurry or partially visible objects should be included because they represent real-world conditions. They help the model become more robust. However, too many low-quality samples can introduce noise. A balance is needed between realism and label quality. Careful labeling is essential.
