"""Swarag Reddy Battu"""
import wf_dataprocessing
import wf_visualization


def main():
    """Extract and filter patent data, then generate visualizations."""
    print("Starting wf_dataprocessing...")
    wf_dataprocessing.main()

    print("\nStarting wf_visualization...")
    wf_visualization.main()

    print("\nPROJECT COMPLETE")


if __name__ == "__main__":
    main()
