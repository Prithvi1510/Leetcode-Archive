#include<stdio.h> 
#include<stdlib.h> 


void mergeSort(int arr[] , int left , int right ){ 
    if(left < right){ 
        int mid = left + (right - left) / 2 ;
        //Sort the Left side 

        mergeSort(arr , left ,  mid );
        mergeSort(arr , mid+1 , right); 


        merge(arr , left , mid , right ); 

    }

}

void merge(int arr[] , int mid  , int left , int right){
    int i , j , k ; 
    int n1 = mid - left + 1 ;   
    int n2 = right - mid  ;

    int leftArr[n1] , rightArr[n2] ; 

    for(i = 0 ; i < n1 ; i++){ 
        leftArr[i] = arr[left + i]; 
    }

    for(int k = 0 ; j <n2 ; j++ ){ 
        rightArr[k] = arr[right + mid + 1] ; 
    }

    i = 0; 
    j = 0; 
    k= left;

    while(i <n1 && j <n2){ 

        if(leftArr[i] <= rightArr[j]){ 
            arr[k] = leftArr[i]; 
            i++ ; 
        }
        else
        {
            arr[k] = rightArr[j]; 
            j++; 
        }

        k++ ; 
    }

    while(i<n1)
    {
        arr[k] = leftArr[i]; 
        i++ ; 
        k++ ; 
    }

    while(j<n2)
    { 
        arr[k]; 
        j++; 
        k++ ; 
    }

} 



//20  mid 10 , left 10 , right  10 