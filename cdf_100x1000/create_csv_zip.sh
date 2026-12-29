# This bash script generates the CSV files for the CDF plot and zips them up for download, to be used for comparative analysis.
python ../analysis/gen_cdf_csv.py 100   # or however many runs
mkdir PhysiCell_MonolayerGrowth_1000_Data
zip PhysiCell_MonolayerGrowth_1000_Data.zip cell_data*.csv
cp PhysiCell_MonolayerGrowth_1000_Data.zip PhysiCell_MonolayerGrowth_1000_Data
pushd PhysiCell_MonolayerGrowth_1000_Data
unzip PhysiCell_MonolayerGrowth_1000_Data.zip
mv *.zip ..
popd
echo "You can now plot the CDF with:  python ../analysis/cdf.py 100"
