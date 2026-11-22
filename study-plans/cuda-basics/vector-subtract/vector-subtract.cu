#include <cuda_runtime.h>

__global__ void vector_sub(const float* A, const float* B, float* C, int N) {
    // Store N element-wise results in C; this kernel returns no value.
        // 1. Calculate the unique global ID for the current thread:
    // - blockIdx.x : The index of the current thread block within the grid.
    // - blockDim.x : The total number of threads inside each block (256 here).
    // - threadIdx.x: The local index of this thread within its own block (0 to 255).


    // 2. Boundary check:
    // Total threads launched = blocks * 256, which may be slightly larger than N.
    // This check prevents extra threads from reading or writing past the end 
    // of the arrays, avoiding illegal memory access (segmentation faults).
    int idx = blockIdx.x * blockDim.x + threadIdx.x;
    // 3. Perform the element-wise subtraction in GPU global memory.
    // Each thread handles exactly one index 'idx'.
    if (idx < N) {
        C[idx] = A[idx] - B[idx];
    }
}

extern "C" void solve(const float* A, const float* B, float* C, int N) {
    int threads = 256;
    int blocks = (N + threads - 1) / threads;
    vector_sub<<<blocks, threads>>>(A, B, C, N);
    cudaDeviceSynchronize();
}