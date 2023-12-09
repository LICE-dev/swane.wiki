**SWANe** includes an easy-to-use interface for managing patient records, importing DICOM images, generating and executing workflow, and exporting results.

## Home

The **HOME** tab of SWANe user interface shows the results of dependency presence and version check processes.

If a dependency is missing or obsolete, an error message and a link to the dependency installation guide is displayed.

![home-error](https://github.com/LICE-dev/swane/assets/65612564/fad06444-4b11-4477-8d05-048d7485c706)

If a license or an optional dependency is missing, a warning message and a link to the referred instructions is displayed.

![home-warning](https://github.com/LICE-dev/swane/assets/65612564/12f82f5b-b319-41b2-b88f-bf3761bcdb37)

For a complete installation guide, see the [**Getting Started**](https://github.com/LICE-dev/swane/wiki/03-Getting-Started) section of this wiki.

ⓘInfo

When SWANe starts for the first time, the user needs to to choose a master working directory to store the patient subfolders.

The user can change the master working directory in the application preferences.

 ![Shape1](RackMultipart20231204-1-abwxnz_html_28bf50b814878ca5.gif)

## Patient Tab

When creating or uploading a patient subfolder, a patient tab consisting of three subtabs is opened in the SWANe interface: **Data Load** , **Workflow Execution** , and **Result export**.

![](RackMultipart20231204-1-abwxnz_html_a92353b18f9706f0.png)

**Fig. 2 - Patient load option**

![](RackMultipart20231204-1-abwxnz_html_b2f21f18da4764ed.png)

**Fig. 3 - Patient Tab Screen**

ⓘInfo

The **Create new patient** option will create a new patient subfolder inside the SWANe master working directory. This subfolder will contain all the results, logs and info related to this patient and the workflows launched on its series (see the **For Nerds** chapter for further details).

After the creation of a patient subfolder, the user can access and modify it using the **Load existing patient** option and selecting the desired patient subfolder from inside the SWANe master working directory.

 ![Shape2](RackMultipart20231204-1-abwxnz_html_8067b563f797bb4.gif)

## Data Load subtab

In the **Data Load** subtab, the user can select a folder for scanning DICOM files.

The found series are listed in the right section.

⚠Warning

The DICOM files must have the same Patient ID, otherwise SWANe will return an error.

The Patient ID check has been implemented to avoid the erroneous loading of DICOM files referred to different patients in the same patient folder.

If DICOM files with different Patient IDs refer to the same patient, the workflows can still be executed by placing the files in different folders based on their Patient IDs.

 ![Shape3](RackMultipart20231204-1-abwxnz_html_286d6b08a05401d3.gif)

![](RackMultipart20231204-1-abwxnz_html_9fb71ed6dbc892.png)

**Fig. 4 - Data Load subtab Screen**

ⓘInfo

Some data slots have tooltips to help the User to correctly use them.

Move your mouse cursor on **ⓘ** symbol, if any, to show the tooltip.

 ![Shape4](RackMultipart20231204-1-abwxnz_html_89e87a460a15d83f.gif)

The user can select and copy a series to the patient's chart using one of the **Import** buttons in the left section.

It is also possible to delete a series from the patient's chart using the **Clear** button.

⚠Warning

The 3D T1w series is mandatory for the start of the workflow.

 ![Shape5](RackMultipart20231204-1-abwxnz_html_992e20dcb6aae199.gif)

![](RackMultipart20231204-1-abwxnz_html_ae25d4ac3a111e26.png)

**Fig. 5 - Data Load subtab - DCOM selection**

## Workflow subtab

In the **Workflow execution** subtab, the user can manage the preferences and execution of workflow types.

The user can choose between **structural** and **morpho-functional** workflows, described in details in the following sections.

Each of these workflows will set up a predefined list of analysis.

The user can change them at will through the **Workflow preferences** button.

![](RackMultipart20231204-1-abwxnz_html_302ff3ed781c1dce.png)

**Fig. 6 - Workflow subtab - Workflow selection**

ⓘInfo

If an external dependency (e.g.: FreeSurfer for recon-all) or series (e.g.: DTI for tractography) is missing, the relative analysis preference will be disabled.

 ![Shape6](RackMultipart20231204-1-abwxnz_html_a312b5277a843b6b.gif)

![](RackMultipart20231204-1-abwxnz_html_22e098eae0e2192e.png)

**Fig. 7 - Workflow subtab - Workflow preferences**

After setting preferences and clicking the **Generate SWANe workflow** button, SWANe will show the list of chosen analyses on the left section.

The user can click on one of the analyses on the left section to preview it in the right section.

![](RackMultipart20231204-1-abwxnz_html_cd686a9cd0ace0db.png)

**Fig. 8 - Workflow subtab - Workflow execution**

The user can start the workflow with the **Execute SWANe Workflow** button.

SWANe will display a status icon next to the steps of each analysis. The user can expand the list of phases of an analysis by clicking on the arrow next to its name.

ⓘInfo

In case of error during the execution of one of the scheduled steps, SWANe will continue the other analyses, if possible.

 ![Shape7](RackMultipart20231204-1-abwxnz_html_a312b5277a843b6b.gif)

![](RackMultipart20231204-1-abwxnz_html_3ff883013a79df6d.png)

**Fig. 9 - Workflow subtab - Workflow processing**

## Results Export subtab

In the **Results export** subtab, the user can view the results of tests performed on the patient during the current or previous sessions.

⚠Warning

If there is a missing results folder in the patient's folder, this subtab will be disabled until the first workflow execution is finished.

 ![Shape8](RackMultipart20231204-1-abwxnz_html_601e26b3a76aaa0.gif)

ⓘInfo

If the optional external dependency 3D Slicer is installed in the system, the user can export the analysis results to a 3D Slicer scene using the **Export results into Slicer scene** button.

SWANe will generate a 3D model of the tractography results and display functional maps on cortical surfaces, if available.

 ![Shape9](RackMultipart20231204-1-abwxnz_html_f563f063fc5f5411.gif)

![](RackMultipart20231204-1-abwxnz_html_9fa3c54f7e4efa05.png)

**Fig. 10 - Result export subtab**