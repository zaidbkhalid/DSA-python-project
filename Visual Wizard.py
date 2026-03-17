"""
Visual Wizard - Educational Sorting Algorithm Visualizer
A high-end, interactive web application for visualizing sorting algorithms
"""

import streamlit as st
import plotly.graph_objects as go
import numpy as np
import time
from typing import List, Tuple, Generator
import random

# Page configuration
st.set_page_config(
    page_title="Visual Wizard - Sorting Visualizer",
    page_icon="🔮",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for dark theme and styling
st.markdown("""
    <style>
    .main {
        background-color: #0e1117;
    }
    .stApp {
        background-color: #0e1117;
    }
    h1 {
        color: #00ff88;
        text-align: center;
        font-family: 'Courier New', monospace;
        text-shadow: 0 0 10px #00ff88;
    }
    .stat-box {
        background-color: #1e2130;
        padding: 20px;
        border-radius: 10px;
        border: 2px solid #00ff88;
        text-align: center;
        box-shadow: 0 0 15px rgba(0, 255, 136, 0.3);
    }
    .stat-value {
        font-size: 2em;
        color: #00ff88;
        font-weight: bold;
    }
    .stat-label {
        color: #888;
        font-size: 0.9em;
    }
    .narrative-box {
        background-color: #1e2130;
        padding: 20px;
        border-radius: 10px;
        border-left: 4px solid #ffeb3b;
        margin: 20px 0;
        color: #ffffff;
        font-family: 'Courier New', monospace;
        min-height: 100px;
        box-shadow: 0 0 15px rgba(255, 235, 59, 0.2);
    }
    </style>
""", unsafe_allow_html=True)

# Initialize session state
if 'array' not in st.session_state:
    st.session_state.array = list(range(1, 51))
    random.shuffle(st.session_state.array)
if 'is_sorting' not in st.session_state:
    st.session_state.is_sorting = False
if 'comparisons' not in st.session_state:
    st.session_state.comparisons = 0
if 'swaps' not in st.session_state:
    st.session_state.swaps = 0
if 'narrative' not in st.session_state:
    st.session_state.narrative = "Ready to visualize sorting algorithms. Select an algorithm and click 'Start Sorting'!"
if 'sorted_indices' not in st.session_state:
    st.session_state.sorted_indices = set()
if 'active_indices' not in st.session_state:
    st.session_state.active_indices = set()


def create_bar_chart(array: List[int], active_indices: set = None, sorted_indices: set = None):
    """Create a Plotly bar chart with color coding"""
    if active_indices is None:
        active_indices = set()
    if sorted_indices is None:
        sorted_indices = set()
    
    # Create color array based on state
    colors = []
    for i in range(len(array)):
        if i in sorted_indices:
            colors.append('#00ff00')  # Green for sorted
        elif i in active_indices:
            colors.append('#ffeb3b')  # Yellow for active comparisons
        else:
            # Viridis-like gradient from purple to yellow-green
            normalized = array[i] / max(array)
            colors.append(f'rgb({int(68 + normalized * 187)}, {int(1 + normalized * 254)}, {int(84 + normalized * 100)})')
    
    fig = go.Figure(data=[
        go.Bar(
            x=list(range(len(array))),
            y=array,
            marker=dict(
                color=colors,
                line=dict(color='#0e1117', width=1)
            ),
            hovertemplate='<b>Index:</b> %{x}<br><b>Value:</b> %{y}<extra></extra>'
        )
    ])
    
    fig.update_layout(
        paper_bgcolor='#0e1117',
        plot_bgcolor='#1e2130',
        font=dict(color='#ffffff'),
        xaxis=dict(
            showgrid=False,
            showticklabels=False,
            title=""
        ),
        yaxis=dict(
            showgrid=True,
            gridcolor='#2a2d3a',
            title="Value"
        ),
        height=500,
        margin=dict(l=40, r=40, t=40, b=40),
        showlegend=False
    )
    
    return fig


# Sorting Algorithm Implementations
class SortingAlgorithms:
    @staticmethod
    def bubble_sort(array: List[int], speed: float, placeholder_chart, placeholder_narrative, 
                    stats_comp, stats_swap) -> List[int]:
        """Bubble Sort with step-by-step visualization"""
        arr = array.copy()
        n = len(arr)
        comparisons = 0
        swaps = 0
        sorted_indices = set()
        
        placeholder_narrative.markdown(
            '<div class="narrative-box">🫧 <b>Bubble Sort</b> - Starting the sorting process. '
            'This algorithm repeatedly steps through the list, compares adjacent elements, and swaps them if they are in the wrong order.</div>',
            unsafe_allow_html=True
        )
        time.sleep(speed)
        
        for i in range(n):
            swapped = False
            placeholder_narrative.markdown(
                f'<div class="narrative-box">🫧 <b>Bubble Sort - Pass {i+1}/{n}</b><br>'
                f'Starting a new pass through the array. The largest unsorted element will "bubble up" to its correct position.</div>',
                unsafe_allow_html=True
            )
            
            for j in range(0, n - i - 1):
                comparisons += 1
                placeholder_narrative.markdown(
                    f'<div class="narrative-box">🫧 <b>Bubble Sort - Pass {i+1}/{n}</b><br>'
                    f'Comparing elements at indices {j} and {j+1}: values {arr[j]} and {arr[j+1]}.<br>'
                    f'{"✓ Swapping needed!" if arr[j] > arr[j+1] else "✓ Already in correct order."}</div>',
                    unsafe_allow_html=True
                )
                
                fig = create_bar_chart(arr, active_indices={j, j+1}, sorted_indices=sorted_indices)
                placeholder_chart.plotly_chart(fig, use_container_width=True, key=f"bubble_{i}_{j}")
                
                stats_comp.markdown(f'<div class="stat-box"><div class="stat-value">{comparisons}</div><div class="stat-label">Comparisons</div></div>', unsafe_allow_html=True)
                stats_swap.markdown(f'<div class="stat-box"><div class="stat-value">{swaps}</div><div class="stat-label">Swaps</div></div>', unsafe_allow_html=True)
                
                time.sleep(speed)
                
                if arr[j] > arr[j + 1]:
                    arr[j], arr[j + 1] = arr[j + 1], arr[j]
                    swaps += 1
                    swapped = True
                    
                    fig = create_bar_chart(arr, active_indices={j, j+1}, sorted_indices=sorted_indices)
                    placeholder_chart.plotly_chart(fig, use_container_width=True, key=f"bubble_{i}_{j}_swap")
                    stats_swap.markdown(f'<div class="stat-box"><div class="stat-value">{swaps}</div><div class="stat-label">Swaps</div></div>', unsafe_allow_html=True)
                    time.sleep(speed)
            
            sorted_indices.add(n - i - 1)
            
            if not swapped:
                placeholder_narrative.markdown(
                    f'<div class="narrative-box">🫧 <b>Bubble Sort - Early Termination</b><br>'
                    f'No swaps were made in this pass. The array is now sorted!</div>',
                    unsafe_allow_html=True
                )
                for k in range(n - i - 1):
                    sorted_indices.add(k)
                break
        
        fig = create_bar_chart(arr, sorted_indices=sorted_indices)
        placeholder_chart.plotly_chart(fig, use_container_width=True, key="bubble_final")
        placeholder_narrative.markdown(
            '<div class="narrative-box">✅ <b>Bubble Sort Complete!</b><br>'
            'All elements are now in their correct sorted positions.</div>',
            unsafe_allow_html=True
        )
        
        return arr

    @staticmethod
    def quick_sort(array: List[int], speed: float, placeholder_chart, placeholder_narrative,
                   stats_comp, stats_swap) -> List[int]:
        """Quick Sort with step-by-step visualization"""
        arr = array.copy()
        comparisons = [0]
        swaps = [0]
        sorted_indices = set()
        
        placeholder_narrative.markdown(
            '<div class="narrative-box">⚡ <b>Quick Sort</b> - Starting the divide-and-conquer sorting process. '
            'This algorithm picks a pivot element and partitions the array around it.</div>',
            unsafe_allow_html=True
        )
        time.sleep(speed)
        
        def partition(low: int, high: int) -> int:
            pivot = arr[high]
            pivot_value = pivot
            i = low - 1
            
            placeholder_narrative.markdown(
                f'<div class="narrative-box">⚡ <b>Quick Sort - Partitioning</b><br>'
                f'Selected pivot: {pivot_value} (at index {high})<br>'
                f'Partitioning range: indices {low} to {high}</div>',
                unsafe_allow_html=True
            )
            
            fig = create_bar_chart(arr, active_indices={high}, sorted_indices=sorted_indices)
            placeholder_chart.plotly_chart(fig, use_container_width=True, key=f"quick_pivot_{low}_{high}")
            time.sleep(speed)
            
            for j in range(low, high):
                comparisons[0] += 1
                placeholder_narrative.markdown(
                    f'<div class="narrative-box">⚡ <b>Quick Sort - Partitioning</b><br>'
                    f'Comparing element {arr[j]} (index {j}) with pivot {pivot_value}<br>'
                    f'{"✓ Element is smaller, moving to left partition" if arr[j] < pivot else "→ Element is larger, stays in right partition"}</div>',
                    unsafe_allow_html=True
                )
                
                fig = create_bar_chart(arr, active_indices={j, high}, sorted_indices=sorted_indices)
                placeholder_chart.plotly_chart(fig, use_container_width=True, key=f"quick_compare_{low}_{high}_{j}")
                stats_comp.markdown(f'<div class="stat-box"><div class="stat-value">{comparisons[0]}</div><div class="stat-label">Comparisons</div></div>', unsafe_allow_html=True)
                time.sleep(speed)
                
                if arr[j] < pivot:
                    i += 1
                    arr[i], arr[j] = arr[j], arr[i]
                    swaps[0] += 1
                    
                    fig = create_bar_chart(arr, active_indices={i, j}, sorted_indices=sorted_indices)
                    placeholder_chart.plotly_chart(fig, use_container_width=True, key=f"quick_swap_{low}_{high}_{j}")
                    stats_swap.markdown(f'<div class="stat-box"><div class="stat-value">{swaps[0]}</div><div class="stat-label">Swaps</div></div>', unsafe_allow_html=True)
                    time.sleep(speed)
            
            arr[i + 1], arr[high] = arr[high], arr[i + 1]
            swaps[0] += 1
            sorted_indices.add(i + 1)
            
            placeholder_narrative.markdown(
                f'<div class="narrative-box">⚡ <b>Quick Sort - Pivot Placed</b><br>'
                f'Pivot {pivot_value} is now in its correct position at index {i + 1}<br>'
                f'All elements to the left are smaller, all to the right are larger.</div>',
                unsafe_allow_html=True
            )
            
            fig = create_bar_chart(arr, active_indices={i + 1}, sorted_indices=sorted_indices)
            placeholder_chart.plotly_chart(fig, use_container_width=True, key=f"quick_pivot_placed_{low}_{high}")
            stats_swap.markdown(f'<div class="stat-box"><div class="stat-value">{swaps[0]}</div><div class="stat-label">Swaps</div></div>', unsafe_allow_html=True)
            time.sleep(speed)
            
            return i + 1
        
        def quick_sort_recursive(low: int, high: int):
            if low < high:
                placeholder_narrative.markdown(
                    f'<div class="narrative-box">⚡ <b>Quick Sort - Recursive Call</b><br>'
                    f'Sorting subarray from index {low} to {high}</div>',
                    unsafe_allow_html=True
                )
                time.sleep(speed)
                
                pi = partition(low, high)
                quick_sort_recursive(low, pi - 1)
                quick_sort_recursive(pi + 1, high)
            elif low == high:
                sorted_indices.add(low)
        
        quick_sort_recursive(0, len(arr) - 1)
        
        fig = create_bar_chart(arr, sorted_indices=sorted_indices)
        placeholder_chart.plotly_chart(fig, use_container_width=True, key="quick_final")
        placeholder_narrative.markdown(
            '<div class="narrative-box">✅ <b>Quick Sort Complete!</b><br>'
            'All partitions have been sorted and merged.</div>',
            unsafe_allow_html=True
        )
        
        return arr

    @staticmethod
    def merge_sort(array: List[int], speed: float, placeholder_chart, placeholder_narrative,
                   stats_comp, stats_swap) -> List[int]:
        """Merge Sort with step-by-step visualization"""
        arr = array.copy()
        comparisons = [0]
        swaps = [0]
        sorted_indices = set()
        
        placeholder_narrative.markdown(
            '<div class="narrative-box">🔀 <b>Merge Sort</b> - Starting the divide-and-conquer sorting process. '
            'This algorithm recursively divides the array into halves, sorts them, and merges them back together.</div>',
            unsafe_allow_html=True
        )
        time.sleep(speed)
        
        def merge(left: int, mid: int, right: int):
            left_part = arr[left:mid + 1]
            right_part = arr[mid + 1:right + 1]
            
            placeholder_narrative.markdown(
                f'<div class="narrative-box">🔀 <b>Merge Sort - Merging</b><br>'
                f'Merging two sorted subarrays:<br>'
                f'Left: indices {left} to {mid} (values: {left_part})<br>'
                f'Right: indices {mid + 1} to {right} (values: {right_part})</div>',
                unsafe_allow_html=True
            )
            
            active_range = set(range(left, right + 1))
            fig = create_bar_chart(arr, active_indices=active_range, sorted_indices=sorted_indices)
            placeholder_chart.plotly_chart(fig, use_container_width=True, key=f"merge_{left}_{mid}_{right}_start")
            time.sleep(speed)
            
            i = j = 0
            k = left
            
            while i < len(left_part) and j < len(right_part):
                comparisons[0] += 1
                
                placeholder_narrative.markdown(
                    f'<div class="narrative-box">🔀 <b>Merge Sort - Merging</b><br>'
                    f'Comparing {left_part[i]} (from left) with {right_part[j]} (from right)<br>'
                    f'{"✓ Taking from left partition" if left_part[i] <= right_part[j] else "✓ Taking from right partition"}</div>',
                    unsafe_allow_html=True
                )
                stats_comp.markdown(f'<div class="stat-box"><div class="stat-value">{comparisons[0]}</div><div class="stat-label">Comparisons</div></div>', unsafe_allow_html=True)
                
                if left_part[i] <= right_part[j]:
                    arr[k] = left_part[i]
                    i += 1
                else:
                    arr[k] = right_part[j]
                    j += 1
                
                swaps[0] += 1
                fig = create_bar_chart(arr, active_indices={k}, sorted_indices=sorted_indices)
                placeholder_chart.plotly_chart(fig, use_container_width=True, key=f"merge_{left}_{mid}_{right}_{k}")
                stats_swap.markdown(f'<div class="stat-box"><div class="stat-value">{swaps[0]}</div><div class="stat-label">Swaps</div></div>', unsafe_allow_html=True)
                time.sleep(speed)
                k += 1
            
            while i < len(left_part):
                arr[k] = left_part[i]
                swaps[0] += 1
                i += 1
                k += 1
                
                fig = create_bar_chart(arr, active_indices={k - 1}, sorted_indices=sorted_indices)
                placeholder_chart.plotly_chart(fig, use_container_width=True, key=f"merge_left_{left}_{mid}_{right}_{k}")
                stats_swap.markdown(f'<div class="stat-box"><div class="stat-value">{swaps[0]}</div><div class="stat-label">Swaps</div></div>', unsafe_allow_html=True)
                time.sleep(speed)
            
            while j < len(right_part):
                arr[k] = right_part[j]
                swaps[0] += 1
                j += 1
                k += 1
                
                fig = create_bar_chart(arr, active_indices={k - 1}, sorted_indices=sorted_indices)
                placeholder_chart.plotly_chart(fig, use_container_width=True, key=f"merge_right_{left}_{mid}_{right}_{k}")
                stats_swap.markdown(f'<div class="stat-box"><div class="stat-value">{swaps[0]}</div><div class="stat-label">Swaps</div></div>', unsafe_allow_html=True)
                time.sleep(speed)
            
            placeholder_narrative.markdown(
                f'<div class="narrative-box">🔀 <b>Merge Sort - Merge Complete</b><br>'
                f'Successfully merged range from index {left} to {right}</div>',
                unsafe_allow_html=True
            )
            
            if right - left + 1 == len(arr):
                for idx in range(len(arr)):
                    sorted_indices.add(idx)
        
        def merge_sort_recursive(left: int, right: int):
            if left < right:
                mid = (left + right) // 2
                
                placeholder_narrative.markdown(
                    f'<div class="narrative-box">🔀 <b>Merge Sort - Dividing</b><br>'
                    f'Splitting array at index {mid}<br>'
                    f'Left half: indices {left} to {mid}<br>'
                    f'Right half: indices {mid + 1} to {right}</div>',
                    unsafe_allow_html=True
                )
                time.sleep(speed)
                
                merge_sort_recursive(left, mid)
                merge_sort_recursive(mid + 1, right)
                merge(left, mid, right)
        
        merge_sort_recursive(0, len(arr) - 1)
        
        fig = create_bar_chart(arr, sorted_indices=sorted_indices)
        placeholder_chart.plotly_chart(fig, use_container_width=True, key="merge_final")
        placeholder_narrative.markdown(
            '<div class="narrative-box">✅ <b>Merge Sort Complete!</b><br>'
            'All subarrays have been divided, sorted, and merged back together.</div>',
            unsafe_allow_html=True
        )
        
        return arr

    @staticmethod
    def insertion_sort(array: List[int], speed: float, placeholder_chart, placeholder_narrative,
                      stats_comp, stats_swap) -> List[int]:
        """Insertion Sort with step-by-step visualization"""
        arr = array.copy()
        comparisons = 0
        swaps = 0
        sorted_indices = {0}
        
        placeholder_narrative.markdown(
            '<div class="narrative-box">📌 <b>Insertion Sort</b> - Starting the sorting process. '
            'This algorithm builds the final sorted array one item at a time, by inserting each element into its correct position.</div>',
            unsafe_allow_html=True
        )
        time.sleep(speed)
        
        for i in range(1, len(arr)):
            key = arr[i]
            j = i - 1
            
            placeholder_narrative.markdown(
                f'<div class="narrative-box">📌 <b>Insertion Sort - Step {i}/{len(arr)-1}</b><br>'
                f'Selected element: {key} (at index {i})<br>'
                f'Inserting it into the sorted portion of the array (indices 0 to {i-1})</div>',
                unsafe_allow_html=True
            )
            
            fig = create_bar_chart(arr, active_indices={i}, sorted_indices=sorted_indices)
            placeholder_chart.plotly_chart(fig, use_container_width=True, key=f"insert_{i}_start")
            time.sleep(speed)
            
            while j >= 0:
                comparisons += 1
                placeholder_narrative.markdown(
                    f'<div class="narrative-box">📌 <b>Insertion Sort - Step {i}/{len(arr)-1}</b><br>'
                    f'Comparing {key} with {arr[j]} (at index {j})<br>'
                    f'{"✓ Shifting " + str(arr[j]) + " one position right" if arr[j] > key else "✓ Found correct position for " + str(key)}</div>',
                    unsafe_allow_html=True
                )
                
                fig = create_bar_chart(arr, active_indices={j, i}, sorted_indices=sorted_indices)
                placeholder_chart.plotly_chart(fig, use_container_width=True, key=f"insert_{i}_{j}")
                stats_comp.markdown(f'<div class="stat-box"><div class="stat-value">{comparisons}</div><div class="stat-label">Comparisons</div></div>', unsafe_allow_html=True)
                time.sleep(speed)
                
                if arr[j] > key:
                    arr[j + 1] = arr[j]
                    swaps += 1
                    j -= 1
                    
                    stats_swap.markdown(f'<div class="stat-box"><div class="stat-value">{swaps}</div><div class="stat-label">Swaps</div></div>', unsafe_allow_html=True)
                else:
                    break
            
            arr[j + 1] = key
            sorted_indices.add(i)
            
            placeholder_narrative.markdown(
                f'<div class="narrative-box">📌 <b>Insertion Sort - Step {i}/{len(arr)-1}</b><br>'
                f'Inserted {key} at index {j + 1}<br>'
                f'First {i + 1} elements are now sorted.</div>',
                unsafe_allow_html=True
            )
            
            fig = create_bar_chart(arr, active_indices={j + 1}, sorted_indices=sorted_indices)
            placeholder_chart.plotly_chart(fig, use_container_width=True, key=f"insert_{i}_placed")
            time.sleep(speed)
        
        fig = create_bar_chart(arr, sorted_indices=sorted_indices)
        placeholder_chart.plotly_chart(fig, use_container_width=True, key="insert_final")
        placeholder_narrative.markdown(
            '<div class="narrative-box">✅ <b>Insertion Sort Complete!</b><br>'
            'All elements have been inserted into their correct positions.</div>',
            unsafe_allow_html=True
        )
        
        return arr

    @staticmethod
    def heap_sort(array: List[int], speed: float, placeholder_chart, placeholder_narrative,
                  stats_comp, stats_swap) -> List[int]:
        """Heap Sort with step-by-step visualization"""
        arr = array.copy()
        n = len(arr)
        comparisons = [0]
        swaps = [0]
        sorted_indices = set()
        
        placeholder_narrative.markdown(
            '<div class="narrative-box">🏔️ <b>Heap Sort</b> - Starting the sorting process. '
            'This algorithm first builds a max heap, then repeatedly extracts the maximum element.</div>',
            unsafe_allow_html=True
        )
        time.sleep(speed)
        
        def heapify(n: int, i: int):
            largest = i
            left = 2 * i + 1
            right = 2 * i + 2
            
            placeholder_narrative.markdown(
                f'<div class="narrative-box">🏔️ <b>Heap Sort - Heapifying</b><br>'
                f'Heapifying subtree rooted at index {i} (value: {arr[i]})<br>'
                f'Checking children: left={left if left < n else "none"}, right={right if right < n else "none"}</div>',
                unsafe_allow_html=True
            )
            
            active_set = {i}
            if left < n:
                active_set.add(left)
            if right < n:
                active_set.add(right)
            
            fig = create_bar_chart(arr, active_indices=active_set, sorted_indices=sorted_indices)
            placeholder_chart.plotly_chart(fig, use_container_width=True, key=f"heap_{n}_{i}_check")
            time.sleep(speed)
            
            if left < n:
                comparisons[0] += 1
                stats_comp.markdown(f'<div class="stat-box"><div class="stat-value">{comparisons[0]}</div><div class="stat-label">Comparisons</div></div>', unsafe_allow_html=True)
                if arr[left] > arr[largest]:
                    largest = left
            
            if right < n:
                comparisons[0] += 1
                stats_comp.markdown(f'<div class="stat-box"><div class="stat-value">{comparisons[0]}</div><div class="stat-label">Comparisons</div></div>', unsafe_allow_html=True)
                if arr[right] > arr[largest]:
                    largest = right
            
            if largest != i:
                placeholder_narrative.markdown(
                    f'<div class="narrative-box">🏔️ <b>Heap Sort - Swapping</b><br>'
                    f'Swapping {arr[i]} (index {i}) with {arr[largest]} (index {largest})<br>'
                    f'to maintain max heap property</div>',
                    unsafe_allow_html=True
                )
                
                arr[i], arr[largest] = arr[largest], arr[i]
                swaps[0] += 1
                
                fig = create_bar_chart(arr, active_indices={i, largest}, sorted_indices=sorted_indices)
                placeholder_chart.plotly_chart(fig, use_container_width=True, key=f"heap_{n}_{i}_swap")
                stats_swap.markdown(f'<div class="stat-box"><div class="stat-value">{swaps[0]}</div><div class="stat-label">Swaps</div></div>', unsafe_allow_html=True)
                time.sleep(speed)
                
                heapify(n, largest)
        
        # Build max heap
        placeholder_narrative.markdown(
            '<div class="narrative-box">🏔️ <b>Heap Sort - Building Max Heap</b><br>'
            'Rearranging array into a max heap structure where each parent is larger than its children.</div>',
            unsafe_allow_html=True
        )
        time.sleep(speed)
        
        for i in range(n // 2 - 1, -1, -1):
            heapify(n, i)
        
        placeholder_narrative.markdown(
            '<div class="narrative-box">🏔️ <b>Heap Sort - Max Heap Built</b><br>'
            'The array is now organized as a max heap. Starting extraction phase.</div>',
            unsafe_allow_html=True
        )
        time.sleep(speed)
        
        # Extract elements from heap
        for i in range(n - 1, 0, -1):
            placeholder_narrative.markdown(
                f'<div class="narrative-box">🏔️ <b>Heap Sort - Extracting Maximum</b><br>'
                f'Moving maximum element {arr[0]} to the end (index {i})</div>',
                unsafe_allow_html=True
            )
            
            arr[i], arr[0] = arr[0], arr[i]
            swaps[0] += 1
            sorted_indices.add(i)
            
            fig = create_bar_chart(arr, active_indices={0, i}, sorted_indices=sorted_indices)
            placeholder_chart.plotly_chart(fig, use_container_width=True, key=f"heap_extract_{i}")
            stats_swap.markdown(f'<div class="stat-box"><div class="stat-value">{swaps[0]}</div><div class="stat-label">Swaps</div></div>', unsafe_allow_html=True)
            time.sleep(speed)
            
            heapify(i, 0)
        
        sorted_indices.add(0)
        fig = create_bar_chart(arr, sorted_indices=sorted_indices)
        placeholder_chart.plotly_chart(fig, use_container_width=True, key="heap_final")
        placeholder_narrative.markdown(
            '<div class="narrative-box">✅ <b>Heap Sort Complete!</b><br>'
            'All elements have been extracted from the heap in sorted order.</div>',
            unsafe_allow_html=True
        )
        
        return arr

    @staticmethod
    def shell_sort(array: List[int], speed: float, placeholder_chart, placeholder_narrative,
                   stats_comp, stats_swap) -> List[int]:
        """Shell Sort with step-by-step visualization"""
        arr = array.copy()
        n = len(arr)
        gap = n // 2
        comparisons = 0
        swaps = 0
        sorted_indices = set()
        
        placeholder_narrative.markdown(
            '<div class="narrative-box">🐚 <b>Shell Sort</b> - Starting the sorting process. '
            'This algorithm is an optimized version of insertion sort that compares elements separated by a gap.</div>',
            unsafe_allow_html=True
        )
        time.sleep(speed)
        
        while gap > 0:
            placeholder_narrative.markdown(
                f'<div class="narrative-box">🐚 <b>Shell Sort - New Gap</b><br>'
                f'Current gap size: {gap}<br>'
                f'Performing gapped insertion sort with this gap.</div>',
                unsafe_allow_html=True
            )
            time.sleep(speed)
            
            for i in range(gap, n):
                temp = arr[i]
                j = i
                
                placeholder_narrative.markdown(
                    f'<div class="narrative-box">🐚 <b>Shell Sort - Gap {gap}</b><br>'
                    f'Inserting element {temp} (index {i})<br>'
                    f'Comparing with elements {gap} positions apart</div>',
                    unsafe_allow_html=True
                )
                
                fig = create_bar_chart(arr, active_indices={i}, sorted_indices=sorted_indices)
                placeholder_chart.plotly_chart(fig, use_container_width=True, key=f"shell_{gap}_{i}_start")
                time.sleep(speed)
                
                while j >= gap:
                    comparisons += 1
                    
                    placeholder_narrative.markdown(
                        f'<div class="narrative-box">🐚 <b>Shell Sort - Gap {gap}</b><br>'
                        f'Comparing {temp} with {arr[j - gap]} (at index {j - gap})<br>'
                        f'{"✓ Shifting element" if arr[j - gap] > temp else "✓ Found correct position"}</div>',
                        unsafe_allow_html=True
                    )
                    
                    fig = create_bar_chart(arr, active_indices={j, j - gap}, sorted_indices=sorted_indices)
                    placeholder_chart.plotly_chart(fig, use_container_width=True, key=f"shell_{gap}_{i}_{j}")
                    stats_comp.markdown(f'<div class="stat-box"><div class="stat-value">{comparisons}</div><div class="stat-label">Comparisons</div></div>', unsafe_allow_html=True)
                    time.sleep(speed)
                    
                    if arr[j - gap] > temp:
                        arr[j] = arr[j - gap]
                        swaps += 1
                        j -= gap
                        
                        stats_swap.markdown(f'<div class="stat-box"><div class="stat-value">{swaps}</div><div class="stat-label">Swaps</div></div>', unsafe_allow_html=True)
                    else:
                        break
                
                arr[j] = temp
                
                fig = create_bar_chart(arr, active_indices={j}, sorted_indices=sorted_indices)
                placeholder_chart.plotly_chart(fig, use_container_width=True, key=f"shell_{gap}_{i}_placed")
                time.sleep(speed)
            
            gap //= 2
        
        for idx in range(n):
            sorted_indices.add(idx)
        
        fig = create_bar_chart(arr, sorted_indices=sorted_indices)
        placeholder_chart.plotly_chart(fig, use_container_width=True, key="shell_final")
        placeholder_narrative.markdown(
            '<div class="narrative-box">✅ <b>Shell Sort Complete!</b><br>'
            'Gap has been reduced to 0. Array is now fully sorted.</div>',
            unsafe_allow_html=True
        )
        
        return arr


# Main Application
def main():
    st.markdown("<h1>🔮 Visual Wizard - Sorting Algorithm Visualizer</h1>", unsafe_allow_html=True)
    
    # Sidebar
    with st.sidebar:
        st.markdown("### ⚙️ Controls")
        
        # Algorithm selection
        algorithm = st.selectbox(
            "Select Algorithm",
            ["Bubble Sort", "Quick Sort", "Merge Sort", "Insertion Sort", "Heap Sort", "Shell Sort"],
            key="algorithm_select"
        )
        
        # Array size
        array_size = st.slider(
            "Array Size",
            min_value=10,
            max_value=100,
            value=50,
            step=5,
            key="array_size"
        )
        
        # Speed control
        speed = st.slider(
            "Animation Speed (seconds)",
            min_value=0.01,
            max_value=1.0,
            value=0.1,
            step=0.01,
            key="speed"
        )
        
        # Randomize button
        if st.button("🎲 Randomize Data", use_container_width=True):
            st.session_state.array = list(range(1, array_size + 1))
            random.shuffle(st.session_state.array)
            st.session_state.comparisons = 0
            st.session_state.swaps = 0
            st.session_state.sorted_indices = set()
            st.session_state.active_indices = set()
            st.session_state.narrative = "Array randomized! Ready to sort."
            st.rerun()
        
        # Update array size
        if len(st.session_state.array) != array_size:
            st.session_state.array = list(range(1, array_size + 1))
            random.shuffle(st.session_state.array)
            st.session_state.comparisons = 0
            st.session_state.swaps = 0
            st.session_state.sorted_indices = set()
            st.session_state.active_indices = set()
        
        st.markdown("---")
        
        # Start sorting button
        start_button = st.button("▶️ Start Sorting", use_container_width=True, type="primary")
        
        st.markdown("---")
        st.markdown("### 📊 Statistics")
        stats_comp = st.empty()
        stats_swap = st.empty()
        
        stats_comp.markdown(
            f'<div class="stat-box"><div class="stat-value">{st.session_state.comparisons}</div><div class="stat-label">Comparisons</div></div>',
            unsafe_allow_html=True
        )
        stats_swap.markdown(
            f'<div class="stat-box"><div class="stat-value">{st.session_state.swaps}</div><div class="stat-label">Swaps</div></div>',
            unsafe_allow_html=True
        )
        
        st.markdown("---")
        st.markdown("### ℹ️ About")
        st.markdown("""
        **Visual Wizard** is an educational tool for learning sorting algorithms.
        
        Watch as each algorithm works through the data step-by-step with detailed explanations.
        
        - 🟡 Yellow: Active comparisons
        - 🟢 Green: Sorted elements
        - 🌈 Gradient: Unsorted elements
        """)
    
    # Main content area
    placeholder_narrative = st.empty()
    placeholder_chart = st.empty()
    
    # Display initial state
    placeholder_narrative.markdown(
        f'<div class="narrative-box">{st.session_state.narrative}</div>',
        unsafe_allow_html=True
    )
    
    fig = create_bar_chart(
        st.session_state.array,
        active_indices=st.session_state.active_indices,
        sorted_indices=st.session_state.sorted_indices
    )
    placeholder_chart.plotly_chart(fig, use_container_width=True, key="initial")
    
    # Handle sorting
    if start_button and not st.session_state.is_sorting:
        st.session_state.is_sorting = True
        st.session_state.comparisons = 0
        st.session_state.swaps = 0
        st.session_state.sorted_indices = set()
        st.session_state.active_indices = set()
        
        # Reset stats display
        stats_comp.markdown(
            '<div class="stat-box"><div class="stat-value">0</div><div class="stat-label">Comparisons</div></div>',
            unsafe_allow_html=True
        )
        stats_swap.markdown(
            '<div class="stat-box"><div class="stat-value">0</div><div class="stat-label">Swaps</div></div>',
            unsafe_allow_html=True
        )
        
        # Execute sorting algorithm
        sorter = SortingAlgorithms()
        
        if algorithm == "Bubble Sort":
            sorted_array = sorter.bubble_sort(
                st.session_state.array, speed, placeholder_chart, 
                placeholder_narrative, stats_comp, stats_swap
            )
        elif algorithm == "Quick Sort":
            sorted_array = sorter.quick_sort(
                st.session_state.array, speed, placeholder_chart,
                placeholder_narrative, stats_comp, stats_swap
            )
        elif algorithm == "Merge Sort":
            sorted_array = sorter.merge_sort(
                st.session_state.array, speed, placeholder_chart,
                placeholder_narrative, stats_comp, stats_swap
            )
        elif algorithm == "Insertion Sort":
            sorted_array = sorter.insertion_sort(
                st.session_state.array, speed, placeholder_chart,
                placeholder_narrative, stats_comp, stats_swap
            )
        elif algorithm == "Heap Sort":
            sorted_array = sorter.heap_sort(
                st.session_state.array, speed, placeholder_chart,
                placeholder_narrative, stats_comp, stats_swap
            )
        elif algorithm == "Shell Sort":
            sorted_array = sorter.shell_sort(
                st.session_state.array, speed, placeholder_chart,
                placeholder_narrative, stats_comp, stats_swap
            )
        
        st.session_state.array = sorted_array
        st.session_state.is_sorting = False


if __name__ == "__main__":
    main()